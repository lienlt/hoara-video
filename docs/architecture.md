# Luồng thực thi
hoara đọc spec và gọi engine/compiler.py để kiểm schema, context, asset và capability. Compiler tạo IR theo frame. engine/pipeline.py chọn adapters/title.py cho title và adapters/blender/render.py cho cảnh 3D. components/stage.py định nghĩa mô hình và chuyển động theo thời gian chuẩn hóa. FFmpeg nhận PNG theo thứ tự, trộn âm thanh, mã hóa H.264/AAC. ffprobe đo stream và FFmpeg giải mã toàn bộ để kiểm tra trước khi thay video cũ.

Bộ điều phối chạy tuần tự trong một tiến trình. Không chạy hai job cùng thư mục đầu ra. Bộ nhớ đệm theo shot chưa dùng chung giữa các tập. Không có dịch vụ cloud hoặc hàng đợi phân tán.

## Luồng 2D của LIÊN

Đối số editorial trên CLI đi thẳng vào engine/editorial.py. Registry ảnh riêng nằm ở editorial/episode.json. Trình dựng kiểm SHA-256 của năm PNG trước khi gọi Remotion. W02, W04, ADual và AUiCtrl dùng chung timeline React ở editorial/index.jsx. Xuất qua bộ QA FFmpeg. Các đường dẫn episodes/demo và episodes/reuse giữ bộ thử cũ riêng biệt.
