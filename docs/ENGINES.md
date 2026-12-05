# ENGINES — Phase 1 install record

Date: 4 December 2026, morning, America/Los_Angeles (Pacific Time).
Host: vps3 (Ubuntu 24.04.5 LTS, 12 CPU, 47 GiB RAM, no swap).
Approval: James, 4 December 2026, 8:17 AM PST, for the three engines
recommended in `docs/RESEARCH-01.md`: Meep, Elmer FEM, and pyTDGL.
This file is an install and smoke-test record. It is not a model result
and does not promote any claim onto `main`.

The engines live in an isolated micromamba prefix, `/opt/ag-engines`,
except Elmer FEM, which is not on conda-forge and was installed from the
official Ubuntu PPA into the system prefix. Sentinel, Hermes, and the
cancer-compute queues were left running and were not reconfigured. Builds
and smoke tests were started with `nice -n 19` and `ionice -c3`.

## Versions and licenses

| Engine | Version | License | How it was installed |
| --- | --- | --- | --- |
| Meep (Python package `pymeep`) | 1.35.1, conda-forge build `nompi_py312h7a316d3_100` | GPL-2.0-or-later | Isolated micromamba env `ag-engines`, Python 3.12.16, channel `conda-forge`. The no-MPI build is enough for the serial 2D smoke test. |
| Elmer FEM (`ElmerSolver` / `ElmerGrid`) | Solver reports **26.2-unknown**, compiled 2026-12-02. Ubuntu package `elmerfem-csc` **9.0-0ppa0-202612021450~c4fae8132~ubuntu24.04.1** (the "9.0" string is the PPA packaging version, not a second product version). | GPL-2.0-or-later for the programs; the solver library is LGPL-2.1, as in the official license texts shipped at `/usr/share/elmersolver/license_texts/`. | Official PPA `ppa:elmer-csc-ubuntu/elmer-csc-ppa` on Ubuntu 24.04, `apt-get install --no-install-recommends elmerfem-csc`. No `dist-upgrade`. conda-forge has no `elmerfem` / `elmer` package (checked). |
| pyTDGL (PyPI package `tdgl`) | 0.10.0 | MIT | `pip install tdgl` into the same `ag-engines` env, using the env's pip. Default SuperLU solver (already in SciPy); no UMFPACK, PARDISO, or CuPy extras. |

Supporting tools recorded with the env: micromamba 2.10.0 (binary copied from the existing cancer-tools install into `/opt/ag-engines/bin/micromamba`, then used only with root prefix `/opt/ag-engines`; the cancer prefix was not written to), NumPy 2.5.5, SciPy 1.18.1, HDF5 1.14.6, FFTW 3.3.11 (nompi), MPB 1.12.0 (nompi), Harminv 1.4.3.

## Install commands

Run as root on vps3, after checking free disk. Do not use the cancer-tools or fan-tools prefixes.

```bash
# Isolated micromamba root and env for Meep + pyTDGL
export MAMBA_ROOT_PREFIX=/opt/ag-engines
export CONDA_PKGS_DIRS=/opt/ag-engines/pkgs
export MAMBA_EXTRACT_THREADS=2
install -d -m 0755 /opt/ag-engines/bin /opt/ag-engines/pkgs
cp -a /opt/cancer-tools/bin/micromamba /opt/ag-engines/bin/micromamba   # or install a fresh micromamba 2.10.0 binary
nice -n 19 ionice -c3 /opt/ag-engines/bin/micromamba create --yes \
  -r /opt/ag-engines -n ag-engines \
  -c conda-forge \
  python=3.12 "pymeep=*=nompi*"
nice -n 19 ionice -c3 /opt/ag-engines/envs/ag-engines/bin/pip install --no-cache-dir tdgl
```

Elmer FEM, official apt fallback because it is not on conda-forge:

```bash
add-apt-repository -y ppa:elmer-csc-ubuntu/elmer-csc-ppa
# apt-get update is done by add-apt-repository
DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends elmerfem-csc
```

The PPA install added 55 new packages (gfortran, OpenMPI, MUMPS, Hypre, and their dependencies) and upgraded none. Thirty already-pending system upgrades were left untouched. `apt autoremove` was not run.

A pinned export of the conda env is in `docs/engines-smoke/ag-engines.yml`, with the pip layer also in `docs/engines-smoke/ag-engines-pip-freeze.txt`. Recreate with:

```bash
/opt/ag-engines/bin/micromamba create -r /opt/ag-engines -n ag-engines \
  -f docs/engines-smoke/ag-engines.yml
```

The yaml was exported on this host and is a linux-64 snapshot, not a cross-platform lock.

## Footprint

Disk check before any install, 4 December 2026, 8:20 AM PST: 484 G filesystem, **77 G free (85% used)**, 82,006,110,208 bytes free. About 20 GiB of RAM was available.

After the install, 75 G remained free (still 85% used). Total additional disk consumed was about **1.65 GiB**:

- `/opt/ag-engines` as a whole: **1.3 GB** (`du -sh`). This is the isolated prefix, including the 934 MB `ag-engines` env and a hard-linked micromamba package cache. The no-MPI `pymeep` download was 149.3 MiB of packages (113 packages) before extraction.
- apt `elmerfem-csc` plus 54 new dependencies: apt reported **115 MB of archives** and **349 MB of additional disk**. The `elmerfem-csc` package itself has Installed-Size 115,434 kB (about 113 MB). Binaries: `/usr/bin/ElmerSolver`, `/usr/bin/ElmerGrid`, `/usr/bin/ElmerSolver_mpi`.

Smoke-test peak resident set, from `/usr/bin/time -v`:

| Test | Peak RSS |
| --- | --- |
| Meep 2D waveguide | 120,112 kB (about 117 MiB) |
| Elmer unit-square electrostatics | 28,860 kB (about 28 MiB) |
| pyTDGL thin-film disk | 276,392 kB (about 270 MiB) |

## Smoke tests

Scripts are in `docs/engines-smoke/`. They were run on vps3 under `/opt/ag-engines/smoke` at 8:28–8:32 AM PST, with `OMP_NUM_THREADS=1`, `OPENBLAS_NUM_THREADS=1`, and `MKL_NUM_THREADS=1`. All three passed. The six cancer-compute jobs that were already running stayed at a count of six.

Wall-clock times below include Python or solver startup and are from `/usr/bin/time -v`.

### Meep — 2D straight waveguide

Source: the official Meep Python tutorial "A straight waveguide"
(https://meep.readthedocs.io/en/latest/Python_Tutorials/Basics/):
cell 16 × 8, ε=12 strip of width 1, `ContinuousSource` at frequency 0.15
centered at x=−7, PML thickness 1, resolution 10, run until t=200
(4,000 timesteps). Pass if |Ez| at a downstream probe (x=+6, y=0) is
nonzero, so the guided wave has crossed the cell.

- Script: `docs/engines-smoke/meep_waveguide_2d.py`
- Result: **PASS**. `meep` 1.35.1, `probe_Ez_at_x6 = 1.83854192e-01`.
- Wall clock: **3.29 s** (Meep's own elapsed run time 0.8782 s). User 2.95 s.

### Elmer FEM — unit-square electrostatics

A 20×20-element unit square (`ElmerGrid 1 2` on `square.grd`). On this
mesh the outer-edge boundary IDs are 1 = bottom (y=0), 2 = right (x=1),
3 = top (y=1), 4 = left (x=0). Dirichlet conditions are V=0 on the left
and V=1 on the right; the top and bottom have the natural (zero normal-D)
condition. In air the analytic solution is V(x,y)=x, so V(0.5,0.5)=0.5
and E=−∇V=(−1,0) V/m. The solver is the shipped `StatElecSolve` /
`StatElecSolver`. A small Python checker reads the VTU.

- Scripts: `docs/engines-smoke/square.grd`, `electrostatics.sif`,
  `check_elmer_potential.py`
- Result: **PASS**. 441 nodes. V ranges from 0 to 1 with mean 0.50000000.
  V at the centre is 0.50000000. max |V−x| = 5.529×10⁻¹⁰.
  E at the centre is (−1.000, 0, 0) V/m; max |E−(−1,0,0)| = 1.767×10⁻⁹.
  Linear residual reached 3.188×10⁻¹¹ in 14 iterations.
- Wall clock: **1.34 s** for the solver plus the checker (Elmer reported
  solver REAL time 0.94 s, CPU 0.30 s). User 0.55 s.

### pyTDGL — 2D thin-film disk in a perpendicular field

Uses the official `Device` / `Layer` / `Polygon` / `SolverOptions` /
`solve()` workflow from the pyTDGL docs (Quickstart and Screening
tutorials). The geometry is the disk-in-perpendicular-field case named
as the first test in `docs/RESEARCH-01.md`: a 3 µm-radius disk,
coherence length 1 µm, London depth 2 µm, thickness 0.1 µm, mesh
`max_edge_length = ξ/2`, applied field 1 mT (`ConstantField`),
`solve_time=10`, screening off, default SuperLU. Pass if `solve()`
returns a `Solution` with a finite sheet-current density and a finite
order-parameter magnitude.

- Script: `docs/engines-smoke/pytdgl_disk.py`
- Result: **PASS**. `tdgl` 0.10.0. Mesh with 392 sites.
  |ψ| mean 0.301566, min 0.020265, max 0.854517 (all finite).
  Sheet current density shape (392, 2), max |K| = 3.911 uA per length
  unit (env `current_units=uA`). Output file `pytdgl_disk.h5` (4.95 MB)
  was written on the host and is not in this repository.
- Wall clock: **79.84 s**. User time was 633.12 s, so this run used
  several cores even with OpenBLAS/OpenMP limited to one thread (Numba
  does not honor `OMP_NUM_THREADS` by itself). Later runs should also
  set `NUMBA_NUM_THREADS=1` when the machine is busy. Peak RSS 270 MiB.

To rerun all three on vps3:

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1 MPLBACKEND=Agg
bash docs/engines-smoke/run_smokes.sh /opt/ag-engines/smoke
```

## Reproducibility note

These are the exact commands and package versions that produced the
smoke-test results above, on Ubuntu 24.04.5 LTS, on 4 December 2026.
A later OS update, PPA rebuild, or conda-forge rebuild can change
binaries even when the version string is the same. Recreate the Python
env from `docs/engines-smoke/ag-engines.yml` rather than from a floating
`pymeep` spec if a bitwise-similar env is needed. The Elmer PPA package
is pinned in this file as
`9.0-0ppa0-202612021450~c4fae8132~ubuntu24.04.1`; the solver binary
itself reports 26.2 compiled 2026-12-02.

This record does not start Phase 2 modeling. The next model-only study
in the roadmap remains a documented EHD / ionic-wind case with
independent fluid and electrostatic solvers. Promotion of any model
result onto `main` still needs two engines agreeing within about 5%, a
pull request, and James's approval.

Raw smoke-test logs and the pyTDGL HDF5 file stay on vps3 under
`/opt/ag-engines/smoke/` and are not stored in this repository.
