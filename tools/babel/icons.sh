#!/usr/bin/env bash
# Run after model.py. Reads the exported meshes back through Blender.
set -euo pipefail
cd "$(dirname "$0")/../.."
target=gfx/interface/buildings/TFRKPHN
mkdir -p "$target"
export BABEL_RENDER_DIR="${1:-$(mktemp -d)}"
mkdir -p "$BABEL_RENDER_DIR"
magick gfx/models/buildings/landmarks/TFRKPHN/tfrkphn_lm_atlas_diffuse.dds "$BABEL_RENDER_DIR/atlas.png"
if [[ "${2:-}" != --reuse ]]; then
    blender -b --python-exit-code 1 -P tools/babel/render.py
fi
for stage in 1 2 3 4 5 6; do
    for size in 80 30; do
        suffix=""
        if [[ "$size" == 30 ]]; then suffix="_small"; fi
        magick "$BABEL_RENDER_DIR/v$stage.png" -trim +repage -resize "$((size-2))x$((size-2))" \
            -gravity center -background none -extent "${size}x${size}" \
            \( +clone -modulate 68,25 \) +append -strip PNG32:"$target/tfrkphn_babel_${stage}_icon$suffix.png"
    done
done
