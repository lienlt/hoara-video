# Kiểm định HOARA · HOLD sản xuất

Mốc mã nguồn 8f9781d59ebfbbccac57eb3730d91ed54d6b3729, nền a0a8a47. GitHub Actions [50006556309](https://github.com/lienlt/hoara-video/actions/runs/50006556309) đạt smoke và audit trên mã này. Liệt kê thay đổi bằng `git diff --name-only a0a8a47 HEAD`.

## Phạm vi thực tế

17/17 nguồn truy cập được, 2 checkout nghiên cứu tại SHA cố định, 0 build từ source, 0 render từ checkout nghiên cứu. Hai chương trình cài sẵn Blender 4.3.2 và FFmpeg 7.1.5 đã dựng thật. Xem G01-repository-qualification.md và docs/licenses.md. Chưa kiểm toàn bộ dependency, bảo mật và điều kiện thương mại của từng nguồn.

45 miền yêu cầu được lập danh mục, 22 có module thử nghiệm được chọn và nối vào dự án, 23 hoãn. Chưa đo tổng số năng lực phát hiện hoặc trùng lặp trong upstream. Chưa chứng nhận riêng từng module cho production. Không dùng số miền thay số bài test. Kiến trúc và lệnh trong README.md, docs/architecture.md và docs/render-workflow.md.

## Kiểm thử G09

Chạy scripts/smoke.sh cho preview và unit test. Dùng ./hoara render episodes/demo rồi ./hoara export episodes/demo cho T09. Log theo shot trong out, QA cạnh video. T01–03 kiểm bằng hình trong demo, chỉ ở mức mô hình thử nghiệm.

| ID | Kỳ vọng và thực tế | Kết quả |
|---|---|---|
| T01 | approach đi tới bàn, vị trí tiến từ trái đến cạnh bàn | PASS |
| T02 | look ngồi và chớp mắt, chưa kiểm soát hướng nhìn vào màn hình | FAIL |
| T03 | camera từ toàn thân đến cận mắt, kiểm frame 17 và 35 | PASS |
| T04 | Cắt lớp mắt cần asset giải phẫu đã duyệt | BLOCKED |
| T05 | Siphon cần mô hình đường nước và điều kiện biên | BLOCKED |
| T06 | Thiếu mô phỏng dòng và hạt đã kiểm chứng | BLOCKED |
| T07 | Thiếu cảnh vi mô tương ứng | BLOCKED |
| T08 | Flite, âm nền và SFX tại frame 18, hai stream cùng 3 s. Chưa kiểm sai lệch từng cue trên waveform | BLOCKED |
| T09 | out/demo/full/episode/demo.mp4 đạt 1080 × 1920, 36 frame | PASS |
| T10 | reuse dùng lại toy, thêm title và orb, giải mã đủ 26 frame | PASS |
| T11 | ép dựng lại demo preview, SHA-256 pixel trùng 79b5ca66196e9b77c0a1daf43ce93299f475d1ebba5d6a418f86f6373c00b0ea | PASS |
| T12 | test_t12 chặn missing trước Blender | PASS |
| T13 | test_t13 từ chối cue tại frame 36 | PASS |
| T14 | test_t14 từ chối clip đen 12 frame | PASS |
| T15 | demo đi hết sáu lệnh từ Markdown đến MP4 | PASS |

9 PASS, 1 FAIL, 5 BLOCKED. Đây là bộ kiểm engine, chưa chạy nghiệm thu nội dung của Context. Cần bổ sung gaze target, phân tích cue, rig được duyệt, kiểm tra license từng asset, xác nhận cơ chế khoa học, Human Gate V4.0, mở rộng contract và kiểm định trước khi bật production. P2 chưa triển khai.
