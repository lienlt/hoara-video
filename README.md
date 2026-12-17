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

## Context V1.3

Chạy `python scripts/import-context.py /path/to/HOARA-MASTER-CONTEXT-V1.3.zip` một lần. Trình nhập kiểm SHA-256 trước khi giải nén. Context, tài liệu gốc, ảnh riêng và video nằm ngoài Git. Nếu chưa nhập, CLI chỉ chạy mẫu độc lập. Nếu đã nhập, kiểm phiên bản, registry và ảnh chuẩn, ghi HOLD vào IR. Chưa thực thi toàn bộ 24 miền hoặc Human Gate V4.0.

Xem [kiến trúc](docs/architecture.md), [spec](docs/production-spec-contract.md), [quy trình](docs/render-workflow.md), [kiểm thử](docs/testing.md) và [báo cáo](reports/HOARA-ENGINE-ACQUISITION-REPORT.md). Motion Educator cùng các script cũ vẫn dùng được riêng theo [hướng dẫn cũ](docs/ENGINE_RUNTIME_MAP.md).
