# G02 · Kiểm định môi trường ngày 14/12/2026

**PASS cho smoke test trên CPU bằng SwiftShader.** WebGL2 qua cấu hình Mesa mặc định của tác giả vẫn thất bại. Không đánh giá thẩm mỹ hay tốc độ sản xuất 1080p60.

## Môi trường quan sát được

| Thành phần | Kết quả |
|---|---|
| Codex Cloud | Debian 13.7 x86_64, quota 200000/100000 tương đương 2 CPU, RAM 8 GiB, khoảng 7 GiB đĩa trống ban đầu, không GPU |
| Runtime | Node 24.22.3, npm 11.19.1, Python 3.12.14, NumPy 2.3.5 |
| npm ci | 22 gói, 18 gói font, GSAP 3.15.1, Three.js 0.170.0, @gltf-transform/core 4.5.1 |
| Trình duyệt | Playwright 1.62.1, Chromium headless shell 151.0.7922.34, WebGL2 ANGLE Vulkan 1.3.0 SwiftShader Device (Subzero) |
| Media | FFmpeg và FFprobe 7.1.5-0+deb13u1, libx264, AAC |
| Âm thanh | 52 tệp tải qua fetch.sh khớp checksum, doctor đếm 49 hiệu ứng và 3 bản nhạc, tạo foley, mã hóa knock_1.wav qua AAC vào null thành công |

## Bằng chứng

Đã chạy từ gốc repo bằng Bash theo [hướng dẫn](../docs/ENVIRONMENT_SETUP.md).

```bash
bash scripts/bootstrap.sh
bash scripts/check-environment.sh
bash scripts/smoke-test.sh
```

Bootstrap chạy npm ci, tải Chromium, giải nén Mesa và chạy bash kit/audio/fetch.sh. Doctor sau cấu hình trả về “Ready to make a film.” Lệnh render trong hàm engine sử dụng render.mjs với examples/langit-biru, --jobs 1, --dir và --stills từ 0.25 đến 2.15 giây, bước 0.10 giây. Hình được dựng từ index.html, film.js và các lớp 3D của ví dụ. Quan sát frame đầu, giữa và cuối thấy tiêu đề hiện dần trên cảnh Trái Đất.

FFmpeg mã hóa chuỗi PNG đã hậu kỳ bằng libx264 preset fast CRF 15. FFprobe -count_frames đọc được một luồng H.264 yuv420p 1920×1080, 10/1 fps, 2.000000 giây, 20 frame. FFmpeg giải mã với -xerror và framemd5 cho 20 giá trị phân biệt. Bằng chứng tại out/g02/frame.png, out/g02/smoke.mp4 và out/g02/ffprobe.json trong Cloud.

## Lỗi và phạm vi

- Cache npm mặc định không ghi được. Chuyển cache sang thư mục checkout khắc phục lỗi cài đặt mà vẫn giữ kiểm tra integrity.
- Máy thiếu Mesa ở đường dẫn hệ thống. Mesa lavapipe 25.0.7 cục bộ nhận được WebGL 1 nhưng Chromium báo “ES3 is blocklisted/disabled/unsupported by driver” cho WebGL2. Chưa xác định tính năng driver cụ thể gây lỗi. Thử Playwright 1.51.1 cũng thất bại.
- scripts/runtime.sh thay đường dẫn ICD và, sau lỗi WebGL2, thay cờ ANGLE từ vulkan sang swiftshader trong mã truyền cho Node. Trình duyệt cảnh báo render chậm. Không sửa tệp upstream. Cây Git vendor/motion-educator giữ SHA 77a0767ddaf82f068c91dc1c7f1c367e5749fc21.
- Chưa kiểm thử render cả phim theo phân đoạn, mix.py cho phim dài, API ElevenLabs hay kiểm định nghệ thuật. Không cần khóa dịch vụ cho cảnh này. G02 kết thúc ở đoạn thử không tiếng.

## Đối chiếu hai lần dựng

Lần thử trực tiếp và lần chạy script sau bootstrap tạo cùng SHA-256 cho cả hai tệp.

```text
90cd7d8515391fbe8a308004fb001d8f8fb32d3e81a1352b3bd40fd7f437a2fc  out/g02/frame.png
5cdfbda7cec6b1568480efb83b2dcbfc637994523641ce3a10d4a7784a2efdec  out/g02/smoke.mp4
```
