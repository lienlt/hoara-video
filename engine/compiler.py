import hashlib, json, re
from pathlib import Path
import jsonschema
from .channel_style import policy

ROOT = Path(__file__).resolve().parents[1]


def read(file):
    return json.loads((ROOT / file).read_text())


def digest(data):
    return hashlib.sha256(json.dumps(data, sort_keys=True).encode()).hexdigest()


def context():
    base = ROOT / "context"
    if not base.exists():
        return "TEST_FIXTURE_ONLY"
    if "version: 2.0.0" not in (base / "00-MASTER-CONTEXT.md").read_text():
        raise ValueError("Wrong context version")
    if read(base / "pattern-bank/patterns.json") != read("channel/patterns.json"):
        raise ValueError("Stale channel patterns")
    character = read(base / "registries/registry.json")["character"]
    if character.get("id") != "EPISODE_SPECIFIC" or character.get("fixed_lead") is not False:
        raise ValueError("Stale casting policy")
    return dict(
        version="2.0.0",
        character=character["id"],
        rig=character["rig_status"],
        approval="HOLD",
    )


def unique_fields(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate field " + key)
        result[key] = value
    return result


def compile_spec(path, preview=False):
    text = path.read_text()
    if path.suffix == ".md":
        blocks = re.findall(r"^```json\s*\n(.*?)^```\s*$", text, re.M | re.S)
        if len(blocks) != 1:
            raise ValueError("Expected one JSON block")
        text = blocks[0]
    spec = json.loads(text, object_pairs_hook=unique_fields)
    jsonschema.validate(spec, read("contracts/production-spec.json"))
    assets = read("registry/assets.json")
    caps = {c["id"]: c for c in read("registry/capability-registry.json")}
    required = {"02", "03", "30", "39", "40", "41", "27", "26", "17"}
    if spec["audio"]:
        required.update(["37", "38"])
    w, h = spec["size"]
    if w % 2 or h % 2:
        raise ValueError("Even dimensions required")
    if preview:
        spec["size"] = [max(2, round(n * 180 / max(w, h)) * 2) for n in (w, h)]
    cursor = 0
    seen = set()
    for index, shot in enumerate(spec["shots"]):
        if shot["id"] in seen or any(c[2] <= 0 for c in shot.get("camera", [])):
            raise ValueError(f"shots[{index}] invalid camera or duplicate ID")
        seen.add(shot["id"])
        asset = assets.get(shot["asset"])
        if (
            not asset
            or asset["status"] != spec["mode"]
            or shot["action"] not in asset["actions"]
            or not (ROOT / asset["source"]).is_file()
        ):
            raise ValueError(f'BLOCKED_ASSET shots[{index}] {shot["asset"]}')
        if shot["asset"] == "title":
            required.add("32")
        if shot["action"] == "walk":
            required.add("13")
        shot.update(start=cursor, version=asset["version"])
        cursor += shot["frames"]
    for key in sorted(required):
        if (
            caps[key]["status"] == "DEFERRED"
            or not (ROOT / caps[key]["module"]).is_file()
        ):
            raise ValueError("Missing capability " + key)
    if any(c["frame"] >= cursor for c in spec["audio"]):
        raise ValueError("Cue outside timeline")
    spec["channel"] = dict(
        version="2.0.0", policy=policy(), patterns=read("channel/patterns.json"), review="NOT_RUN"
    )
    spec.update(context=context(), frames=cursor, required=sorted(required))
    jsonschema.validate(spec, read("contracts/production-ir.json"))
    return spec
