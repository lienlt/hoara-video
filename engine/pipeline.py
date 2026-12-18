import json, subprocess
from adapters.title import render_title
from .compiler import ROOT, digest


def run(args, **opts):
    return subprocess.run(args, check=True, **opts)


def render(ir, out, force=False):
    version = subprocess.check_output(["blender", "-v"]).decode().splitlines()[0]
    code = [
        (ROOT / file).read_text()
        for file in ["components/stage.py", "components/cutaway.py", "adapters/blender/render.py"]
    ]
    concat = []
    for shot in ir["shots"]:
        job = dict(shot, size=ir["size"], fps=ir["fps"])
        title = job["asset"] == "title"
        key = (
            [(ROOT / "adapters/title.py").read_text(), job]
            if title
            else [version, code, job]
        )
        folder = out / digest(key)
        folder.mkdir(exist_ok=True)
        source = folder / "job.json"
        source.write_text(json.dumps(job))
        frames = [folder / f"{i:04}.png" for i in range(1, shot["frames"] + 1)]
        if (
            force
            or not (folder / "done").exists()
            or not all(f.is_file() for f in frames)
        ):
            (folder / "done").unlink(missing_ok=True)
            with (folder / "render.log").open("w") as log:
                if title:
                    render_title(job, folder, log)
                else:
                    run(
                        [
                            "blender",
                            "-b",
                            "--factory-startup",
                            "-t",
                            "4",
                            "--python-exit-code",
                            "1",
                            "-P",
                            ROOT / "adapters/blender/render.py",
                            "--",
                            source,
                            folder,
                        ],
                        stdout=log,
                        stderr=subprocess.STDOUT,
                    )
            if not all(f.is_file() for f in frames):
                raise ValueError("Incomplete shot")
            (folder / "done").touch()
        concat.extend(frames)
    # Pipe original PNG frames in timeline order, without intermediate lossy encoding.
    args = [
        "ffmpeg",
        "-loglevel",
        "error",
        "-y",
        "-framerate",
        str(ir["fps"]),
        "-f",
        "image2pipe",
        "-vcodec",
        "png",
        "-i",
        "pipe:0",
    ]
    tracks = {
        "voice": "flite=text=Motion test",
        "sfx": "sine=f=880:d=0.18",
        "bgm": "aevalsrc=0.2*sin(2*PI*220*t)+0.1*sin(2*PI*330*t)",
    }
    mix = []
    for i, cue in enumerate(ir["audio"], 1):
        args.extend(["-f", "lavfi", "-i", tracks[cue["track"]]])
        delay = round(cue["frame"] * 48000 / ir["fps"])
        mix.append(
            f"[{i}:a]aresample=48000,volume={cue['gain']},adelay={delay}S:all=1[a{i}]"
        )
    if mix:
        graph = (
            ";".join(mix)
            + ";"
            + "".join(f"[a{i+1}]" for i in range(len(mix)))
            + f"amix=inputs={len(mix)}:normalize=0,apad[a]"
        )
        args.extend(
            ["-filter_complex", graph, "-map", "0:v", "-map", "[a]", "-c:a", "aac"]
        )
    args.extend(
        [
            "-t",
            str(ir["frames"] / ir["fps"]),
            "-pix_fmt",
            "yuv420p",
            "-c:v",
            "libx264",
            "-threads",
            "4",
            "-movflags",
            "+faststart",
            out / "pending.mp4",
        ]
    )
    with subprocess.Popen(args, stdin=subprocess.PIPE) as proc:
        for frame in concat:
            proc.stdin.write(frame.read_bytes())
        proc.stdin.close()
        if proc.wait():
            raise ValueError("Encoding failed")
    qa(ir, out / "pending.mp4")
    (out / "pending.mp4").replace(out / "video.mp4")
    (out / "signature").write_text(digest(ir))


def qa(ir, path):
    streams = json.loads(
        subprocess.check_output(
            ["ffprobe", "-v", "error", "-show_streams", "-of", "json", path]
        )
    )["streams"]
    video = next(s for s in streams if s["codec_type"] == "video")
    if [video["width"], video["height"]] != ir["size"] or int(video["nb_frames"]) != ir[
        "frames"
    ]:
        raise ValueError("Geometry/frame count mismatch")
    if ir["audio"] and not any(s["codec_type"] == "audio" for s in streams):
        raise ValueError("Missing audio")
    if any(
        abs(float(s["duration"]) - ir["frames"] / ir["fps"]) > max(0.03, 1 / ir["fps"])
        for s in streams
    ):
        raise ValueError("Duration mismatch")
    pixels = subprocess.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
            "-xerror",
            "-i",
            path,
            "-vf",
            "scale=32:32,format=gray",
            "-f",
            "rawvideo",
            "-",
        ]
    )
    for index in range(0, len(pixels), 1024):
        if max(pixels[index : index + 1024]) < 16:
            raise ValueError(f"Black frame {index//1024}")
    report = dict(
        frames=len(pixels) // 1024,
        seconds=[s["duration"] for s in streams],
        size=ir["size"],
    )
    if report["frames"] != ir["frames"]:
        raise ValueError("Missing frames")
    (path.parent / "qa.json").write_text(json.dumps(report))
    return report
