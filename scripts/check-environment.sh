#!/usr/bin/env bash
source "$(dirname "$0")/runtime.sh"
node -v
npm -v
python3 -V
ffprobe -version | sed -n "1p"
npm ls --depth=0
node -p 'require("playwright/package.json").version'
"$cache"/browser/chromium_headless_shell-1234/chrome*/chrome-headless-shell --version
cat /sys/fs/cgroup/{cpu.max,memory.max}
df -h .
(cd kit/audio && sha256sum --quiet -c checksums.sha256)
ffmpeg -v error -i kit/audio/lib/foley/knock_1.wav -c:a aac -f null -
engine doctor
