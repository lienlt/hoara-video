"""Apply the current visual policy to private imports without changing identity files."""
from pathlib import Path
import shutil
import json

OLD = "Dùng 3D hoặc mô phỏng cho cấu trúc không gian và chuyển động vật lý. Lớp SVG/2D HUD giữ nhãn thuật ngữ, mũi tên, vòng phóng to PiP và đối chứng A/B rõ trên điện thoại."
NEW = ("Dùng 2D Editorial Vector với Remotion/React SVG thuần, không WebGL hoặc 3D. "
       "LIÊN dùng năm pose PNG tách nền và mí mắt SVG. W02 là bối cảnh, clipPath kính tròn chuyển vào mặt cắt W04. "
       "Dựng A-DUAL và nút gạt A-UI-CTRL bằng SVG/CSS theo frame. Giữ nhãn và mũi tên rõ trên điện thoại.")


STRUCTURE = "Chia phần giải thích thành đoạn ngắn có nhãn rõ."
CLEAN = "Chia phần giải thích thành đoạn ngắn. Ảnh và video không hiện số trang, tên phần, mã cảnh, ID tài sản, logo góc hay tag cấu trúc. Chỉ hiện lời thoại, thuật ngữ và điều kiện cần so sánh."
EYE = "Dùng A-EYE-2D và A-FILM-2D cho mặt cắt. A-DUAL-2D xếp dọc hai bản cùng viewBox, chỉ đổi nhịp chớp hoặc độ khép. Không vẽ vết nứt mô."


def apply(base):
    for p in Path(base).rglob('*'):
        if p.suffix in ('.md', '.json'):
            old = p.read_text()
            updated = old.replace(OLD, NEW).replace('Ưu tiên 3D cách điệu', 'Dùng 2D Editorial Vector')
            updated = updated.replace(STRUCTURE, CLEAN).replace("Dựng A-DUAL và nút gạt A-UI-CTRL bằng SVG/CSS theo frame.", EYE)
            if updated != old:
                p.write_text(updated)

    master = Path(base) / "00-MASTER-CONTEXT.md"
    if master.exists():
        source = Path(__file__).resolve().parents[1] / "channel/eye-assets.json"
        shutil.copyfile(source, Path(base) / "registries/eye-assets.json")
        if "registries/eye-assets.json" not in master.read_text():
            master.write_text(master.read_text().replace("## Điều phối", "## Điều phối\n" + CLEAN + " Xem [tài sản mắt 2D](registries/eye-assets.json).\n"))

        registry = Path(base) / "registries/registry.json"
        data = json.loads(registry.read_text())
        data["eye_assets"] = "registries/eye-assets.json"
        data["export_policy"] = json.loads(source.read_text())["export_policy"]
        spec = source.parents[1] / "editorial/episode.json"
        if spec.exists():
            data["character"]["editorial"] = json.loads(spec.read_text())
            data["character"]["active_renderer"] = "2D Editorial Vector"
        registry.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
