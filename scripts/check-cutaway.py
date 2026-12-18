"""Check the 202 x 360 preview in episodes/cutaway. Requires numpy and FFmpeg."""
from pathlib import Path
import hashlib
import math
import subprocess
import sys

import numpy as np

video = Path(sys.argv[1])
raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(video),
                               "-pix_fmt", "rgb24", "-f", "rawvideo", "-"])
frames = np.frombuffer(raw, dtype=np.uint8).reshape(120, 360, 202, 3)
errors = []
for i, image in enumerate(frames):
    # Track the amber slider in the central band of the locked camera.
    r, g, b = image[:, 72:130].astype(float).transpose(2, 0, 1)
    y, _ = np.where((r-b > 64) & (r > 140) & (r > g+12))
    if i in (0,119) and len(y) > 20:
        raise ValueError(f"Unexpected exposed piston at frame {i}")
    if 36 <= i <= 83:
        if len(y) < 100:
            raise ValueError(f"Lost piston at frame {i}")
        z = 1.95 + .66 * math.cos(6 * math.pi * i / 119)
        # Approximate projection of the visible front surface at the camera tilt.
        expected = 180 + (2.76 - z - .065) * 360 / 6.36
        errors.append(abs(np.median(y) - expected))
print(f"{len(errors)} open frames, maximum deviation {max(errors):.2f} px")
print(hashlib.sha256(video.read_bytes()).hexdigest())
if max(errors) > 7:
    raise ValueError("Check motion, geometry or framing")
