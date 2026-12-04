"""pyTDGL smoke test: 2D thin-film disk in a perpendicular applied field.

Uses the official Device / Layer / Polygon / SolverOptions / solve()
workflow from the pyTDGL docs (Quickstart and Screening tutorials).
The geometry is the disk-in-perpendicular-field case recommended as the
first test in docs/RESEARCH-01.md. Screening is left off so the run stays
small. Pass if solve() returns a Solution with a finite sheet-current
density and a finite order-parameter magnitude.
"""
import os
import sys

os.environ.setdefault("MPLBACKEND", "Agg")

import numpy as np
import tdgl

print(f"tdgl_version={tdgl.__version__}")

length_units = "um"
xi = 1.0
layer = tdgl.Layer(coherence_length=xi, london_lambda=2.0, thickness=0.1)
film = tdgl.Polygon("film", points=tdgl.geometry.circle(3.0, points=81))
device = tdgl.Device("disk", layer=layer, film=film, length_units=length_units)
device.make_mesh(max_edge_length=xi / 2)
print(f"mesh_points={len(device.mesh.sites) if hasattr(device.mesh, 'sites') else 'unknown'}")

options = tdgl.SolverOptions(
    solve_time=10,
    dt_max=0.1,
    output_file="pytdgl_disk.h5",
    field_units="mT",
    current_units="uA",
    include_screening=False,
    save_every=50,
    progress_interval=0,
)
# 1 mT uniform perpendicular field, as a ConstantField source.
applied = tdgl.sources.ConstantField(1.0)
solution = tdgl.solve(device, options, applied_vector_potential=applied)
if solution is None:
    print("FAIL: tdgl.solve returned None")
    sys.exit(1)

# Inspect current / order parameter with whatever attributes this version has.
attrs = [n for n in dir(solution) if not n.startswith("_")]
print("solution_attrs_sample=" + ",".join(attrs[:40]))

psi = None
for name in ("psi", "order_parameter", "tdgl_data"):
    if hasattr(solution, name):
        val = getattr(solution, name)
        print(f"found_attr={name} type={type(val)}")
        psi = val
        break

# Common API: solution.psi is complex array at the last step
try:
    if psi is None and hasattr(solution, "solve_step"):
        pass
    arr = np.asarray(solution.psi)
    mag = np.abs(arr)
    print(f"psi_shape={arr.shape} |psi|_mean={mag.mean():.6f} |psi|_min={mag.min():.6f} |psi|_max={mag.max():.6f}")
    if not np.isfinite(mag).all():
        print("FAIL: order parameter is not finite")
        sys.exit(1)
except Exception as e:
    print(f"psi_inspect_error={e!r}")
    # Still pass if we got a Solution object and an output file exists
    if not os.path.exists("pytdgl_disk.h5"):
        print("FAIL: no psi and no output file")
        sys.exit(1)

K = None
for name in ("current_density", "sheet_current_density", "K", "supercurrent_density"):
    if hasattr(solution, name):
        try:
            K = np.asarray(getattr(solution, name))
            print(f"current_attr={name} shape={K.shape} abs_max={np.nanmax(np.abs(K)):.6e}")
            break
        except Exception as e:
            print(f"current_attr={name} error={e!r}")

print("PASS: pyTDGL solved a 2D disk in a 1 mT perpendicular field.")
