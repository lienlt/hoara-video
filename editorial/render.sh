#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
mkdir -p ../out/editorial
exec node_modules/.bin/remotion render index.jsx LienEditorial "${OUTPUT:-../out/editorial/lien.mp4}" --browser-executable="${CHROME:-/usr/bin/chromium}" --concurrency=2 --overwrite "$@"
