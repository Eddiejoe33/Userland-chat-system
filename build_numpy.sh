#!/bin/bash
echo "Building numpy for ARMv7l..."
cd ~

# Download numpy source
wget https://files.pythonhosted.org/packages/f4/2d/3e6fe74b6e2b6a7f6f0e5f2b6a3d9b5c2a3f4b5c6d7e8f9a0b1c2d3e4f5/numpy-1.21.6.tar.gz
tar -xzf numpy-1.21.6.tar.gz
cd numpy-1.21.6

# Create site.cfg without BLAS
cat > site.cfg << 'CFG'
[openblas]
libraries = 
library_dirs = 
include_dirs = 

[blas]
libraries = 
library_dirs = 
include_dirs = 

[lapack]
libraries = 
library_dirs = 
include_dirs = 
CFG

# Build with ARM flags
python3 setup.py build --fcompiler=gnu95 \
  --cpu-baseline="neon" \
  --cpu-dispatch="none" \
  build_ext --inplace

# Install
python3 setup.py install --user
