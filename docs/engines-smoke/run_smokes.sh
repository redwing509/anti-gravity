#!/bin/bash
set -euo pipefail
# Niced, single-threaded smoke tests. Do not touch other queues.
export OMP_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export MKL_NUM_THREADS=1
export NUMBA_NUM_THREADS=1
export MEEP_NUM_CORES=1
export MPLBACKEND=Agg
export MAMBA_ROOT_PREFIX=/opt/ag-engines
PY=/opt/ag-engines/envs/ag-engines/bin/python
ROOT="$(cd "$(dirname "$0")" && pwd)"
OUT="${1:-/opt/ag-engines/smoke}"
mkdir -p "$OUT"
TIME="/usr/bin/time"
run_one() {
  local name="$1"; shift
  local dir="$OUT/$name"
  mkdir -p "$dir"
  echo "======= START $name $(date -u +%Y-%m-%dT%H:%M:%SZ) =======" | tee "$dir/run.log"
  set +e
  nice -n 19 ionice -c3 $TIME -v -o "$dir/time.txt" "$@" >>"$dir/run.log" 2>&1
  local rc=$?
  set -e
  echo "======= END $name rc=$rc $(date -u +%Y-%m-%dT%H:%M:%SZ) =======" | tee -a "$dir/run.log"
  echo "$rc" > "$dir/rc"
  # extract wall time and max RSS
  awk '
    /Elapsed \(wall clock\) time/ {print}
    /Maximum resident set size/ {print}
    /User time \(seconds\)/ {print}
    /System time \(seconds\)/ {print}
    /Exit status/ {print}
  ' "$dir/time.txt" | tee -a "$dir/run.log"
  return $rc
}

echo "cancer_running_before=$(ls /opt/cancer-compute/queue/running | wc -l)"

# 1. Meep
cp "$ROOT/meep_waveguide_2d.py" "$OUT/meep_waveguide_2d.py"
( cd "$OUT" && run_one meep "$PY" "$OUT/meep_waveguide_2d.py" )

# 2. Elmer electrostatics
mkdir -p "$OUT/elmer"
cp "$ROOT/square.grd" "$ROOT/electrostatics.sif" "$ROOT/ELMERSOLVER_STARTINFO" "$ROOT/check_elmer_potential.py" "$OUT/elmer/"
(
  cd "$OUT/elmer"
  echo "======= ElmerGrid =======" | tee -a grid.log
  nice -n 19 ionice -c3 ElmerGrid 1 2 square.grd >>grid.log 2>&1
  # ElmerGrid writes mesh into ./square/ by default when the file is square.grd
  if [ -d square ]; then
    # Either copy mesh files into . or point Mesh DB at square
    # Our sif says Mesh DB "." "." so copy/link the mesh here.
    cp -a square/* . 2>/dev/null || true
  fi
  ls -la | tee -a grid.log
)
run_one elmer bash -lc "cd '$OUT/elmer' && ElmerSolver && /opt/ag-engines/envs/ag-engines/bin/python check_elmer_potential.py electrostatics_t0001.vtu"

# 3. pyTDGL
cp "$ROOT/pytdgl_disk.py" "$OUT/pytdgl_disk.py"
( cd "$OUT" && run_one pytdgl "$PY" "$OUT/pytdgl_disk.py" )

echo "cancer_running_after=$(ls /opt/cancer-compute/queue/running | wc -l)"
echo "DONE"
for n in meep elmer pytdgl; do
  echo "$n rc=$(cat $OUT/$n/rc 2>/dev/null || echo missing)"
done
