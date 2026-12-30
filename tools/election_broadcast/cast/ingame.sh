#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p work
node masks.cjs
node league.cjs
g++ -O3 -std=c++17 -fopenmp strip.cpp -o work/strip
work/strip >work/sports.rgba
node skin.cjs
node lanes.cjs
node interface.cjs
node verify.cjs
