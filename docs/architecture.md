# Luồng thực thi
hoara đọc spec và gọi engine/compiler.py để kiểm schema, context, asset và capability. Compiler tạo IR theo frame. engine/pipeline.py chọn adapters/title.py cho title và adapters/blender/render.py cho cảnh 3D. components/stage.py định nghĩa mô hình và chuyển động theo thời gian chuẩn hóa. FFmpeg nhận PNG theo thứ tự, trộn âm thanh, mã hóa H.264/AAC. ffprobe đo stream và FFmpeg giải mã toàn bộ để kiểm tra trước khi thay video cũ.

Bộ điều phối chạy tuần tự trong một tiến trình. Không chạy hai job cùng thư mục đầu ra. Bộ nhớ đệm theo shot chưa dùng chung giữa các tập. Không có dịch vụ cloud hoặc hàng đợi phân tán.

## Kết xuất 3D

Cảnh Blender Cycles dùng ánh chính ấm và viền lạnh, camera trực giao và 30 fps. FFmpeg ghép lời, âm thanh và tiêu đề hậu kỳ. Xem [đặc tả kênh](../channel/README.md).
