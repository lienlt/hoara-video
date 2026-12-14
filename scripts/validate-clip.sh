#!/usr/bin/env bash
source "$(dirname "$0")/runtime.sh"
frames=${1:?PNG directory required}
out="$root/out/g02"
for t in $(seq 25 10 215); do
  printf -v name 'still-%03d.%02d.png' "$((t/100))" "$((t%100))"
  test -s "$frames/$name"
done
# Finished PNGs already include the upstream finishing pass.
ffmpeg -y -v error -framerate 10 -pattern_type glob -i "$frames/still-*.png"   -c:v libx264 -preset fast -crf 15 -pix_fmt yuv420p -movflags +faststart "$out/smoke.mp4"
cp "$frames/still-000.85.png" "$out/frame.png"
ffprobe -v error -count_frames -show_entries stream=codec_name,width,height,pix_fmt,avg_frame_rate,nb_read_frames,duration -of json "$out/smoke.mp4" | tee "$out/ffprobe.json"
python3 - "$out" <<'PY'
import json, sys, subprocess, pathlib
p = pathlib.Path(sys.argv[1])
s, = json.loads((p/'ffprobe.json').read_text())['streams']
if (s['codec_name'],s['width'],s['height'],s['avg_frame_rate'],int(s['nb_read_frames']),float(s['duration'])) != ('h264',1920,1080,'10/1',20,2.0):
    sys.exit('Unexpected stream')
data = subprocess.check_output(['ffmpeg','-v','error','-xerror','-i',str(p/'smoke.mp4'),'-f','framemd5','-'],text=True)
hashes = {line.split(',')[-1] for line in data.splitlines() if not line.startswith('#')}
if len(hashes) != 20:
    sys.exit('Repeated frames')
print('20 distinct decoded frames')
PY
