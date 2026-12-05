"""Meep smoke test: 2D dielectric waveguide, official tutorial geometry.

Source: Meep Python tutorial "A straight waveguide"
https://meep.readthedocs.io/en/latest/Python_Tutorials/Basics/
(cell 16 x 8, epsilon=12 strip of width 1, ContinuousSource freq 0.15 at
x=-7, PML 1, resolution 10, run until 200).

Pass if |Ez| is nonzero at a downstream probe (x=+6, y=0) after the
run, i.e. the guided wave has propagated across the cell.
"""
import sys
import meep as mp

cell = mp.Vector3(16, 8, 0)
geometry = [
    mp.Block(
        mp.Vector3(1e20, 1, 0),
        center=mp.Vector3(0, 0),
        material=mp.Medium(epsilon=12),
    )
]
sources = [
    mp.Source(
        mp.ContinuousSource(frequency=0.15),
        component=mp.Ez,
        center=mp.Vector3(-7, 0),
    )
]
sim = mp.Simulation(
    cell_size=cell,
    boundary_layers=[mp.PML(1.0)],
    geometry=geometry,
    sources=sources,
    resolution=10,
)
sim.run(until=200)
ez = float(sim.get_array(center=mp.Vector3(6, 0), size=mp.Vector3(), component=mp.Ez))
print(f"meep_version={mp.__version__}")
print(f"probe_Ez_at_x6={ez:.8e}")
if abs(ez) < 1e-12:
    print("FAIL: downstream Ez is essentially zero; the waveguide did not propagate.")
    sys.exit(1)
print("PASS: downstream Ez is nonzero after 200 Meep time units.")
