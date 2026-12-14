#!/usr/bin/env bash
source "$(dirname "$0")/runtime.sh"
out="$root/out/g02"
mkdir -p "$out"
frames=$(mktemp -d "$out/frames.XXXXXX")
times=$(python3 -c 'print(",".join(f"{i/100:.2f}" for i in range(25,216,10)))')
engine render "$PWD/examples/langit-biru" --dir "$frames" --jobs 1 --stills "$times"
bash "$root/scripts/validate-clip.sh" "$frames"
