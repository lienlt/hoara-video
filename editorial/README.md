# HÓA RA • 2D Editorial Vector

Mẫu dọc 20 giây về chớp mắt, 1080 × 1920, 24 fps. Bản duyệt hình im lặng. Các câu về nước mắt và hình giải phẫu cần duyệt chuyên môn trước phát hành. Đây là sơ đồ diễn giải, không mô phỏng tốc độ khô thực tế.

## Chạy độc lập

Dùng Node 24, npm và Chromium. Tại thư mục chứa index.jsx, chạy `npm ci` rồi `bash render.sh`. Biến CHROME trỏ tới trình duyệt nếu khác /usr/bin/chromium. Biến OUTPUT đặt đường dẫn MP4. Với mã trên GitHub, giải nén gói pose riêng vào thư mục này để có public/lien/0.png đến 4.png. Gói dự án riêng đã có ảnh. Xem điều khoản cấp phép Remotion trước khi triển khai thương mại.

## Kết cấu

| Thành phần | Frame tại 24 fps | Cách dựng |
|---|---|---|
| W02 | 0–100 và 372–479 | Phòng làm việc SVG, ba nhịp mở và cảnh chốt |
| Kính | 101–122 | clipPath tròn mở từ tròng kính ở pose 2 |
| W04 | 123–215 | Đường SVG mô tả màng nước mắt trên giác mạc |
| A-DUAL | 216–371 | Đặt cạnh nhau hai thời điểm sau chớp mắt |
| A-UI-CTRL | 287–302 | Nút gạt A sang B chạy theo frame |

Mỗi pose dùng hệ tọa độ 512 × 512 có alpha. 0 nhìn điện thoại, 1 ngạc nhiên, 2 tự kiểm tra, 3 dẫn giải, 4 mỉm cười. Mí mắt vẽ riêng bằng SVG. Khi thay ảnh, cập nhật tọa độ eyes, tâm kính và hash của ảnh trong episode.json. Mọi thay đổi theo thời gian lấy từ useCurrentFrame. Không dùng đồng hồ, nguồn mạng lúc render, Math.random, WebGL hay cảnh 3D.

Chạy `bash check.sh` để so hash pixel đoạn chuyển kính. Ghim trình duyệt và phông chữ khi đối chiếu máy khác. Mute Test 3s và Squint Test 1s cần người xem thực hiện. Dấu HOLD trong episode.json chỉ trạng thái chờ duyệt.
