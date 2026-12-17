"""Create the private V1.4 context from the pinned original or a V1.4 export."""

import hashlib
import json
import re
import sys
import tempfile
import zipfile
from pathlib import Path

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
from engine.channel_style import apply

target = root / "context"
archive = Path(sys.argv[1])
patterns = (root / "channel/patterns.json").read_text()
rules = json.loads(patterns)
original = "67a9a41eb146b67fda376dabeaacf61f6584b53ee1b6f766a78dfe58a9504137"


def save(file, data):
    file.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def section(rule):
    return f"## {rule['title']}\n\n{rule['rule']}\n\n{rule['acceptance']}\n"


def upgrade(base):
    bank = base / "pattern-bank"
    bank.mkdir()
    (bank / "patterns.json").write_text(patterns)
    (bank / "README.md").write_text((root / "channel/README.md").read_text())
    master = base / "00-MASTER-CONTEXT.md"
    text = master.read_text().split("## Trạng thái")[0]
    text = text.replace("version: 1.3.0", "version: 1.4.0")
    text = re.sub(
        "Các lựa chọn màu.*",
        "Áp dụng [tám quy tắc toàn kênh](pattern-bank/README.md) cho mọi tập.",
        text,
    )
    master.write_text(
        text
        + "\n## Nghiệm thu\nXem [bảng kiểm](tests/ACCEPTANCE.md). Giữ HOLD nếu thiếu tài sản hoặc phê duyệt.\n"
    )
    registry = base / "registries/registry.json"
    data = json.loads(registry.read_text())
    data.update(version="1.4.0", patterns="pattern-bank/patterns.json")
    save(registry, data)
    for domain in data["domains"]:
        n = int(domain["id"][2:])
        file = base / domain["file"]
        text = re.split(r"## (?:Bổ sung V1\.|Pattern routing)", file.read_text())[0]
        text = re.sub(r"version: 1\.\d\.0", "version: 1.4.0", text)
        if n in (5, 7, 8, 9, *range(10, 19)):
            text = (
                text.split("## Mục đích")[0]
                + "## Đầu vào và đầu ra"
                + text.split("## Đầu vào và đầu ra")[1].split("## Nghiệm thu")[0]
                + "## Bàn giao"
                + text.split("## Bàn giao")[1]
            )
        selected = [r for r in rules if n in r["domains"] or n == 23]
        file.write_text(
            text.rstrip()
            + "\n\n"
            + "\n".join(map(section, selected))
            + "\nÁp dụng [đặc tả toàn kênh](../pattern-bank/README.md).\n"
        )
    universe = base / "registries/character-universe.json"
    cast = json.loads(universe.read_text())
    cast.update(
        version="1.4.0",
        supporting=[],
        mechanism=[],
        sheets=[s for s in cast["sheets"] if s["kind"] in ("master", "role")],
    )
    save(universe, cast)
    (base / "registries/CHARACTER-UNIVERSE.md").write_text(
        "# LIÊN\n\nCác vai C01–C08 cùng một định danh. Ảnh tổng quan chỉ để tham khảo.\n\n"
        + section(rules[1])
    )
    benchmark = base / "registries/CHARACTER-BENCHMARK.md"
    benchmark.write_text(
        benchmark.read_text().replace("phạm vi 31 sheet", "phạm vi vai của LIÊN")
    )
    tests = base / "tests/ACCEPTANCE.md"
    rows = [
        line for line in tests.read_text().splitlines() if not line.startswith("| T12 ")
    ]
    tests.write_text(
        "\n".join(rows)
        + "\n\n## Kiểm tra từng tập\n\n"
        + "".join(f"- [ ] {r['title']} — {r['acceptance']}\n" for r in rules)
    )
    (base / "CHANGELOG.md").write_text(
        "# V1.4\n\nThay kho pattern cũ bằng tám quy tắc toàn kênh. Bản gốc lưu riêng trong ZIP V1.3.\n"
    )


with tempfile.TemporaryDirectory(
    dir=root / "out" if (root / "out").exists() else root
) as tmp:
    base = Path(tmp) / "context"
    sha = hashlib.sha256(archive.read_bytes()).hexdigest()
    with zipfile.ZipFile(archive) as z:
        if sha == original:
            z.extractall(
                base,
                [name for name in z.namelist() if not name.startswith("pattern-bank/")],
            )
            upgrade(base)
        elif sha in {
            (root / "channel/context.sha256").read_text().strip(),
            (root / "channel/context-2d.sha256").read_text().strip(),
            (root / "channel/context-locked.sha256").read_text().strip(),
        }:
            z.extractall(base)
        else:
            sys.exit("Unknown archive")
    apply(base)
    if (base / "pattern-bank/patterns.json").read_text() != patterns:
        sys.exit("Stale pattern bank")
    if target.exists():
        if "--upgrade" not in sys.argv or sha != original:
            sys.exit("Existing context. Use the original ZIP with --upgrade.")
        with zipfile.ZipFile(archive) as z:
            files = {
                p.relative_to(target).as_posix()
                for p in target.rglob("*")
                if p.is_file()
            }
            if files != set(z.namelist()) or any(
                (target / f).read_bytes() != z.read(f) for f in files
            ):
                sys.exit(
                    "Existing context differs from original. Preserve local edits."
                )
        backup = Path(tmp) / "previous"
        target.rename(backup)
        try:
            base.rename(target)
        except OSError:
            backup.rename(target)
            raise
    else:
        base.rename(target)
