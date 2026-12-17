"""Synchronize the design contract while retaining local assets and approvals."""
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHANNEL = ROOT / "channel"


def policy():
    data = json.loads((CHANNEL / "policy.json").read_text())
    if hashlib.sha256((CHANNEL / data["source"]).read_bytes()).hexdigest() != data["sha256"]:
        raise ValueError("Channel specification hash mismatch")
    return data


def apply(base):
    base = Path(base)
    lock = policy()
    bank = base / "pattern-bank"
    previous = json.loads((bank / "patterns.json").read_text())
    rules = {r["id"]: r for r in json.loads((CHANNEL / "patterns.json").read_text())}
    for p in base.rglob("*.md"):
        if p.parent == bank:
            continue
        text = old = p.read_text()
        for r in previous:
            if r["id"] in rules:
                for field in ("rule", "acceptance"):
                    text = text.replace(r[field], rules[r["id"]][field])
        if text != old:
            p.write_text(text)
    for name in ("patterns.json", "README.md", "policy.json", lock["source"]):
        shutil.copyfile(CHANNEL / name, bank / name)
    shutil.copyfile(CHANNEL / "eye-assets.json", base / "registries/eye-assets.json")
    master = base / "00-MASTER-CONTEXT.md"
    text = master.read_text().replace("status: READY_FOR_REVIEW", "status: DESIGN_ONLY")
    for old in ("Ưu tiên 3D cách điệu", "Dùng 2D Editorial Vector"):
        text = text.replace(old + ", 9:16, 60–90 giây linh hoạt.",
                            "Dùng 2D Editorial Vector, 9:16, chọn thời lượng theo mode A/B/C.")
    if lock["id"] not in text:
        intro = (f"## Điều phối\nĐọc [{lock['id']}](pattern-bank/{lock['source']}) trước khi thiết kế. "
                 "Chuẩn này thay các chỉ dẫn sáng tạo và kỹ thuật xung đột. "
                 "Chỉ khóa thiết kế. Giữ nguyên kiểm chứng nguồn, quyền và phê duyệt.\n")
        text = text.replace("## Điều phối", intro, 1)
    master.write_text(text)
    registry = base / "registries/registry.json"
    data = json.loads(registry.read_text())
    data.update(channel_spec="pattern-bank/" + lock["source"], policy="pattern-bank/policy.json",
                design_status=lock["scope"], eye_assets="registries/eye-assets.json",
                export_policy=lock["export_policy"])
    character = data["character"]
    character.update(active_asset="A-LIEN", active_renderer="2D Editorial Vector",
                     asset_status=lock["shared"]["A-LIEN"])
    character.pop("editorial", None)
    character["legacy_demo"] = json.loads((ROOT / "editorial/episode.json").read_text())
    registry.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    apply(ROOT / "context")
