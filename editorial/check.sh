#!/usr/bin/env bash
# Compare decoded pixels from two independent renders on the same Chromium build.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
for run in 1 2; do
  OUTPUT="$tmp/$run.mp4" ./render.sh --scale=0.5 --frames=98-126 >"$tmp/render-$run.log" 2>&1
  ffmpeg -v error -i "$tmp/$run.mp4" -map 0:v -f hash "$tmp/$run.sha256"
done
cmp "$tmp/1.sha256" "$tmp/2.sha256"
cat "$tmp/1.sha256"
