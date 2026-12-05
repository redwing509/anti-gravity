"""Check the Elmer unit-square electrostatics VTU against V=x."""
import sys
from pathlib import Path
import numpy as np

path = Path(sys.argv[1] if len(sys.argv) > 1 else "electrostatics_t0001.vtu")
b = path.read_bytes()
marker = b'<AppendedData encoding="raw">'
i = b.find(marker)
j = b.find(b"_", i + len(marker))
data = b[j + 1 :]

def block(offset):
    n = int.from_bytes(data[offset : offset + 4], "little")
    return data[offset + 4 : offset + 4 + n]

pot = np.frombuffer(block(0), dtype="<f8")
efield = np.frombuffer(block(7064), dtype="<f8").reshape(-1, 3)
pts = np.frombuffer(block(19576), dtype="<f8").reshape(-1, 3)
assert pot.size == pts.shape[0] == 441, (pot.size, pts.shape)

d = np.linalg.norm(pts - [0.5, 0.5, 0], axis=1)
k = int(d.argmin())
vmax_err = float(np.max(np.abs(pot - pts[:, 0])))
e_err = np.max(np.abs(efield - [-1.0, 0.0, 0.0]))
print(f"n_points={pot.size}")
print(f"V_min={pot.min():.8f} V_max={pot.max():.8f} V_mean={pot.mean():.8f} V_rms={np.sqrt(np.mean(pot**2)):.8f}")
print(f"center_xyz={pts[k].tolist()} V_center={pot[k]:.8f} E_center={efield[k].tolist()}")
print(f"max_abs_V_minus_x={vmax_err:.3e}")
print(f"max_abs_E_minus_ex={e_err:.3e} E_mean={efield.mean(axis=0).tolist()}")

# Linear elements should recover the linear exact solution very closely.
ok_v = vmax_err < 1e-6
ok_c = abs(pot[k] - 0.5) < 1e-6
# E = -grad V, so E = (-1, 0, 0) V/m. Derived E can be slightly less accurate.
ok_e = e_err < 1e-3
if ok_v and ok_c and ok_e:
    print("PASS: potential matches V=x and E is within 1e-3 of (-1,0,0) V/m.")
    sys.exit(0)
print("FAIL: unit-square electrostatics does not match the analytic V=x field.")
sys.exit(1)
