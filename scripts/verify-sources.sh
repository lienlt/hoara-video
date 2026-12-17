#!/bin/bash
set -eu
while read -r url sha; do
  dir=.sources/${url##*/}
  test "$(git -C "$dir" rev-parse HEAD)" = "$sha"
  test -z "$(git -C "$dir" status --porcelain)"
done < registry/research.lock
