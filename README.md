# HÓA RA · Universal Video Engine

[HOARA-CHANNEL-SPEC-v0.3-2D-LOCKED](channel/README.md) áp dụng cho mọi tập mới và audit. Chỉ khóa thiết kế. Mẫu 24 fps im lặng và các bài kiểm thử Blender cũ không đạt chuẩn xuất bản 30 fps. Khi có context riêng đã giải nén, chạy `python -m engine.channel_style` từ gốc repo để đồng bộ quy tắc.


Luồng chính của LIÊN là [2D Editorial Vector](editorial/README.md), dùng React, Remotion, SVG/CSS và năm PNG riêng. Cài Python theo requirements.txt, Node 24, Chromium, FFmpeg và ffprobe. Đặt gói pose vào editorial/public/lien trước khi chạy.

```sh
npm ci --prefix editorial
./hoara validate editorial
./hoara inspect-assets editorial
./hoara compile editorial
./hoara render editorial
./hoara qa editorial
./hoara export editorial
```

Tệp xuất ở out/editorial/full/LIEN-Editorial.mp4. Dùng --preview cho cả render, qa và export nếu cần bản 540 × 960. Tuyến này chạy độc lập với Blender.

## Bộ kiểm thử 3D cũ

Dùng Python 3.12 trong virtualenv, Blender 4.3.2, FFmpeg 7.1.5 có ffprobe, flite, drawtext, libx264 và font DejaVu Sans. Chạy từ thư mục gốc.

```sh
python -m pip install -r requirements.txt
./hoara validate episodes/demo/spec.md
./hoara compile episodes/demo/spec.md
./hoara inspect-assets episodes/demo/spec.md
./hoara render episodes/demo --preview
./hoara qa episodes/demo --preview
./hoara export episodes/demo --preview
```

Mở `out/demo/preview/episode/demo.mp4`. Bỏ --preview ở cả ba lệnh cuối để dựng và xuất 1080 × 1920. Tập reuse minh họa ghép cảnh từ hai bộ dựng.

## Context V1.4

[Đặc tả toàn kênh](channel/README.md) và [tám pattern](channel/patterns.json) thay thế kho cũ. Compiler đưa đầy đủ quy tắc vào channel.patterns trong IR kể cả khi thiếu ZIP. Trạng thái NOT_RUN yêu cầu kiểm nội dung riêng. QA kỹ thuật không tự chấm Mute Test, Squint Test hoặc xác thực Claim Ledger.

- Cài mới bằng `python scripts/import-context.py /path/to/HOARA-MASTER-CONTEXT-V1.4.zip`. Có thể dùng ZIP gốc V1.3 để tạo V1.4.
- Nâng cấp bản V1.3 nguyên gốc bằng `python scripts/import-context.py /path/to/HOARA-MASTER-CONTEXT-V1.3.zip --upgrade`. Giữ ZIP cũ để đối chiếu. Nếu có chỉnh sửa riêng, script dừng trước khi thay thư mục.
- Ảnh nhận diện và context đầy đủ nằm ngoài Git. Thiếu rig hoặc phê duyệt vẫn giữ HOLD.

Xem [kiến trúc](docs/architecture.md), [spec](docs/production-spec-contract.md), [quy trình](docs/render-workflow.md), [kiểm thử](docs/testing.md) và [báo cáo](reports/HOARA-ENGINE-ACQUISITION-REPORT.md). Motion Educator cùng các script cũ vẫn dùng được riêng theo [hướng dẫn cũ](docs/ENGINE_RUNTIME_MAP.md).

## Tài sản mắt 2D

Xem [hợp đồng ba tài sản](channel/eye-assets.json) và [cách dùng React/SVG](editorial/README.md). Sau khi cài npm, chạy `bash editorial/export-assets.sh` để xuất SVG và kiểm thử độc lập với ảnh LIÊN. Bản HOARA-Context-2D.zip dùng cùng trình nhập context trên bản cài mới. Thư mục assets/lien trong ZIP chứa năm PNG riêng để đặt vào editorial/public/lien. Không thêm tài sản nhận diện vào Git.
