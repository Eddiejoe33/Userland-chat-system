#!/bin/bash
# Force ATLAS and disable OpenBLAS
export OPENBLAS_CORETYPE=ARMV8
export OMP_NUM_THREADS=1
export BLAS=/usr/lib/arm-linux-gnueabihf/atlas/libblas.so
export LAPACK=/usr/lib/arm-linux-gnueabihf/atlas/liblapack.so
export LD_PRELOAD=/usr/lib/arm-linux-gnueabihf/atlas/libblas.so

# Disable OpenBLAS
unset OPENBLAS_NUM_THREADS
unset GOTO_NUM_THREADS

exec python3 "$@"
