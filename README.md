# HÓA RA · Universal Video Engine

Lệnh chính là `./hoara`. Bản thử nghiệm chạy trên CPU, dựng mô hình kiểm thử bằng Blender và ghép tiêu đề, âm thanh, video bằng FFmpeg. Chỉ nhận TEST_FIXTURE. Chưa duyệt sản xuất kênh.

## Chạy nhanh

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
