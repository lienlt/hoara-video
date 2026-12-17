"""Apply the current visual policy to private imports without changing identity files."""
from pathlib import Path

OLD = "Dùng 3D hoặc mô phỏng cho cấu trúc không gian và chuyển động vật lý. Lớp SVG/2D HUD giữ nhãn thuật ngữ, mũi tên, vòng phóng to PiP và đối chứng A/B rõ trên điện thoại."
NEW = ("Dùng 2D Editorial Vector với Remotion/React SVG thuần, không WebGL hoặc 3D. "
       "LIÊN dùng năm pose PNG tách nền và mí mắt SVG. W02 là bối cảnh, clipPath kính tròn chuyển vào mặt cắt W04. "
       "Dựng A-DUAL và nút gạt A-UI-CTRL bằng SVG/CSS theo frame. Giữ nhãn và mũi tên rõ trên điện thoại.")


def apply(base):
    for p in Path(base).rglob('*'):
        if p.suffix in ('.md', '.json'):
            old = p.read_text()
            updated = old.replace(OLD, NEW).replace('Ưu tiên 3D cách điệu', 'Dùng 2D Editorial Vector')
            if updated != old:
                p.write_text(updated)
