#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
mkdir -p build
node_modules/.bin/esbuild export-assets.jsx --bundle --platform=node --packages=external --outfile=build/export.cjs
node build/export.cjs "$@"
