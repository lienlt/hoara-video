#!/bin/bash
set -euo pipefail
python3 -m unittest discover -s tests -v
for command in validate compile inspect-assets render qa export; do
  ./hoara "$command" episodes/demo/spec.md --preview
done
./hoara render episodes/reuse --preview
./hoara render episodes/demo --preview --shot look
hash_video() {
  ffmpeg -v error -i out/demo/preview/episode/video.mp4 -map 0:v -f hash -
}
first=$(hash_video)
./hoara render episodes/demo --preview --force
test "$first" = "$(hash_video)"
echo "Fixture repeatability matched $first"
