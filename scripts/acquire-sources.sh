#!/bin/bash
set -eu
while read -r url sha; do
  dir=.sources/${url##*/}
  if [ ! -d "$dir" ]; then
    git init -q "$dir"
    git -C "$dir" fetch --depth=1 "$url.git" "$sha"
    git -C "$dir" checkout -q --detach "$sha"
  fi
done < registry/research.lock
scripts/verify-sources.sh
