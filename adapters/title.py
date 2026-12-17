"""Compose UTF-8 title plates with FFmpeg without interpolating author text into filters."""

import subprocess


def render_title(job, folder, log):
    (folder / "title.txt").write_text(job["text"])
    w, h = job["size"]
    fade = max(1, job["frames"] // 4)
    filters = (
        f"drawtext=textfile=title.txt:expansion=none:fontcolor=white:fontsize={max(6,w//14)}:"
        f"x=(w-tw)/2:y=(h-th)/2,fade=in:s=0:n={fade}:color=0x183452,format=rgb24"
    )
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-f",
            "lavfi",
            "-i",
            f"color=0x183452:s={w}x{h}:r={job['fps']}",
            "-vf",
            filters,
            "-frames:v",
            str(job["frames"]),
            "-threads",
            "1",
            "%04d.png",
        ],
        cwd=folder,
        stdout=log,
        stderr=subprocess.STDOUT,
        check=True,
    )
