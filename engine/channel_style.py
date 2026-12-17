"""Synchronize the design contract while retaining local assets and approvals."""
import hashlib
import json
import shutil
import re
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

    bible = base / "02-creative/HC06-Character-Bible.md"
    if bible.exists() and "# HC06 — Nhân vật LIÊN" in bible.read_text():
        archive = bank / "legacy-HC06.md"
        if archive.exists() and archive.read_bytes() != bible.read_bytes():
            raise ValueError("Conflicting archived character bible")
        shutil.copyfile(bible, archive)
        shutil.copyfile(CHANNEL / "casting.md", bible)
    master = base / "00-MASTER-CONTEXT.md"
    text = master.read_text().replace("status: READY_FOR_REVIEW", "status: DESIGN_ONLY")
    text = re.sub(r"(?m)^version: [0-9.]+$", "version: 2.0.0", text)
    text = re.sub(r"(?m)^Đọc \[HOARA-CHANNEL-SPEC-v0.*\n", "", text)
    text = text.replace("Nhân vật LIÊN lấy ảnh người dùng cung cấp làm chuẩn nhận diện.", "")
    text = text.replace("Xem [tài sản mắt 2D](registries/eye-assets.json).", "")
    text = text.replace("HC06 — Nhân vật LIÊN", "HC06 — Casting theo tập")
    text = text.replace("## Tài sản\n", "## Tài sản tham khảo cũ\n")
    for old in ("Ưu tiên 3D cách điệu", "Dùng 2D Editorial Vector"):
        text = text.replace(old + ", 9:16,", "Dùng Blender Python, 9:16,")
    if lock["id"] not in text:
        intro = (f"## Điều phối\nĐọc [{lock['id']}](pattern-bank/{lock['source']}) trước khi thiết kế. "
                 "Casting từng tập. Mọi yêu cầu LIÊN hoặc 2D trong tài liệu cũ chỉ để tham khảo. "
                 "Giữ nguyên kiểm chứng nguồn, quyền và phê duyệt.\n")
        text = text.replace("## Điều phối", intro, 1)
    master.write_text(text)
    registry = base / "registries/registry.json"
    data = json.loads(registry.read_text())
    data.update(version="2.0.0", channel_spec="pattern-bank/" + lock["source"],
                policy="pattern-bank/policy.json", design_status=lock["scope"],
                export_policy=lock["export_policy"])
    if "character_universe" in data:
        data["legacy_character_universe"] = data.pop("character_universe")
    data["casting"] = "02-creative/HC06-Character-Bible.md"
    if "eye_assets" in data:
        data["legacy_eye_assets"] = data.pop("eye_assets")
    character = data.get("character", {})
    if character and character.get("id") != "EPISODE_SPECIFIC":
        data["legacy_character"] = character
    data["character"] = dict(id="EPISODE_SPECIFIC", active_renderer=lock["renderer"],
                             rig_status="REQUIRES_EPISODE_BINDING", **lock["casting"])
    registry.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    apply(ROOT / "context")
