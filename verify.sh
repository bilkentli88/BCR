#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS.txt --quiet
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
base=../budgeted-continual-retrieval-77EC.zip
python check_theory.py
(cd sensitivity && python verify.py)
(cd fields && python audit.py "$base")
(cd precision && python audit.py && python timing.py "$base")
(cd stochastic && python verify.py)
(cd transfer && python check.py)
(cd panel_audit && python audit.py ../pilot_outputs.zip)
