import concurrent.futures, json, re, subprocess, pathlib


def inspect(repo):
    def get(path):
        try:
            return json.loads(
                subprocess.check_output(
                    [
                        "curl",
                        "-fsSL",
                        "--max-time",
                        "18",
                        "https://api.github.com/repos/" + repo + path,
                    ]
                )
            )
        except Exception:
            return {}

    info = get("")
    commits = get("/commits?per_page=1")
    sha = commits[0]["sha"] if commits else None
    if not sha:
        ref = subprocess.run(
            ["git", "ls-remote", "https://github.com/" + repo + ".git", "HEAD"],
            capture_output=True,
            text=True,
        )
        sha = ref.stdout.split()[0] if ref.stdout else None
    return dict(
        url="https://github.com/" + repo,
        sha=sha,
        status="ACCESS_VERIFIED" if sha else "BLOCKED",
        license=(info.get("license") or {}).get("spdx_id"),
        language=info.get("language"),
        updated=info.get("pushed_at"),
        archived=info.get("archived"),
        release=get("/releases/latest").get("tag_name"),
        root=[x["name"] for x in get("/contents") if isinstance(x, dict)],
    )


with concurrent.futures.ThreadPoolExecutor(6) as pool:
    data = list(
        pool.map(
            inspect,
            re.findall(
                r"https://github.com/(\S+)",
                pathlib.Path("registry/sources.txt").read_text(),
            ),
        )
    )
pathlib.Path("registry/source-repositories.json").write_text(
    json.dumps(data, indent=2) + "\n"
)
