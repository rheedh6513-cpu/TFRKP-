#!/bin/bash
set -euo pipefail
mkdir -p work ../preview
node masks.cjs
g++ -Ofast -std=c++17 -fopenmp -march=native cycle.cpp -o work/cycle
OMP_NUM_THREADS=4 work/cycle >work/ride.rgba
