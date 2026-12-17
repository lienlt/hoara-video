# HÓA RA • 2D Editorial Vector

[HOARA-CHANNEL-SPEC-v0.3-2D-LOCKED](../channel/README.md) áp dụng cho mọi tập mới và audit. Chỉ khóa thiết kế. Mẫu 24 fps im lặng và các bài kiểm thử Blender cũ không đạt chuẩn xuất bản 30 fps. Khi có context riêng đã giải nén, chạy `python -m engine.channel_style` từ gốc repo để đồng bộ quy tắc.


Mẫu dọc 20 giây về chớp mắt, 1080 × 1920, 24 fps. Bản duyệt hình im lặng. Các câu về nước mắt và hình giải phẫu cần duyệt chuyên môn trước phát hành. Đây là sơ đồ diễn giải, không mô phỏng tốc độ khô thực tế.

## Chạy độc lập

Dùng Node 24, npm và Chromium. Tại thư mục chứa index.jsx, chạy `npm ci` rồi `bash render.sh`. Biến CHROME trỏ tới trình duyệt nếu khác /usr/bin/chromium. Biến OUTPUT đặt đường dẫn MP4. Với mã trên GitHub, giải nén gói pose riêng vào thư mục này để có public/lien/0.png đến 4.png. Gói dự án riêng đã có ảnh. Xem điều khoản cấp phép Remotion trước khi triển khai thương mại.

## Kết cấu

| Thành phần | Frame tại 24 fps | Cách dựng |
|---|---|---|
| W02 | 0–100 và 372–479 | Phòng làm việc SVG, ba nhịp mở và cảnh chốt |
| Kính | 101–122 | clipPath tròn mở từ tròng kính ở pose 2 |
| W04 | 123–215 | Đường SVG mô tả màng nước mắt trên giác mạc |
| A-DUAL-2D | 216–371 | Hai mắt xếp dọc, chỉ đổi một biến |

Mỗi pose dùng hệ tọa độ 512 × 512 có alpha. 0 nhìn điện thoại, 1 ngạc nhiên, 2 tự kiểm tra, 3 dẫn giải, 4 mỉm cười. Mí mắt vẽ riêng bằng SVG. Khi thay ảnh, cập nhật tọa độ eyes, tâm kính và hash của ảnh trong episode.json. Mọi thay đổi theo thời gian lấy từ useCurrentFrame. Không dùng đồng hồ, nguồn mạng lúc render, Math.random, WebGL hay cảnh 3D.

Chạy `bash check.sh` để so hash pixel đoạn chuyển kính. Ghim trình duyệt và phông chữ khi đối chiếu máy khác. Mute Test 3s và Squint Test 1s cần người xem thực hiện. Dấu HOLD trong episode.json chỉ trạng thái chờ duyệt.

## Tài sản mắt 2D

Dùng `bash export-assets.sh` để xuất tám SVG độc lập và kiểm tra cả hai chế độ. Tệp eye.jsx chỉ phụ thuộc React. Mỗi Eye2D và Film2D là một nhóm SVG dùng chung viewBox 0 0 640 420. Đặt Film2D ngay sau Eye2D để dải cyan nằm trên cùng. Mỗi mask có ID riêng. Dual2D dùng khung dọc 1080 × 1920.

- Eye2D nhận upper_lid_q từ 0 (mở) đến 1 (khép) và show_cutaway để bật hoặc ẩn chi tiết bên trong. Chỉ mí trên chuyển động.
- Film2D nhận state là uniform hoặc patchy. wipe_progress chạy từ 0 đến 1 theo chiều quét. Khi đạt 1, dải nước mắt liền lại. Chỉ vùng mask thay đổi.
- Dual2D nhận frame hiện tại và reset_signal là frame bắt đầu chu kỳ chung. timing giữ độ khép giống nhau và đổi khoảng giữa hai lần chớp. closure giữ chu kỳ và đổi độ khép tối đa bên dưới bằng b_max_q, mặc định 0.7. Đây là tham số đồ họa minh họa.
- Chạy `OUTPUT=/tmp/closure.mp4 bash render.sh --props='{"mode":"closure"}' --frames=216-371` để xem đoạn đối chứng độ khép. Mặc định toàn tập dùng timing.

Chỉ dùng mã, số trang và tên phần trong tài liệu hoặc metadata. Không đưa lên hình. Chữ trong khung hình dành cho lời kể, tên cấu trúc và điều kiện đối chứng.
