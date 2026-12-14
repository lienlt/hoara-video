# Thiết lập Codex Cloud cho G02

Chạy từ gốc lienlt/hoara-video trên Debian 13 x86_64. Ảnh Cloud đã có Node ≥20, npm, Python 3 với NumPy, FFmpeg có libx264 và AAC, FFprobe, curl, dpkg-deb, LLVM 19, Vulkan loader và các thư viện hệ thống Chromium. Phiên bản đã thử có trong [báo cáo](../reports/G02_ENVIRONMENT_VALIDATION.md). Cần quyền ghi vào checkout, mở cổng HTTP loopback và tải từ npm, CDN Playwright, deb.debian.org và assets.mixkit.co.

```bash
bash scripts/bootstrap.sh
bash scripts/check-environment.sh
bash scripts/smoke-test.sh
```

Bootstrap đã gọi kiểm tra môi trường ở cuối. Có thể chạy riêng lệnh thứ hai khi dùng lại Cloud. Khi đổi đường dẫn checkout, chạy lại bootstrap vì ICD trỏ tới thư viện tuyệt đối. Không chạy bootstrap đồng thời với render vì npm ci dựng lại node_modules.

## Cài đặt và giới hạn

- npm ci cài theo lockfile gốc. Playwright 1.62.1 và Chromium headless shell cài riêng trong out/runtime. Cache npm và font đặt tại đường dẫn có quyền ghi. Script không cần sudo.
- Trên máy CPU, doctor.mjs và render.mjs chỉ tìm lvp_icd.json ở /usr/share/vulkan/icd.d hoặc /etc/vulkan/icd.d. Cloud thiếu cả hai. Bootstrap xác thực SHA-256 gói Mesa Debian 25.0.7-2+deb13u1 và giải nén cục bộ. Nếu mirror không còn gói hoặc checksum sai, script dừng.
- scripts/runtime.sh truyền mã công cụ qua stdin của Node từ kit/tools, đổi đường dẫn tìm ICD trong bộ nhớ. Bootstrap kiểm tra Vulkan trước và lưu kết quả ở out/runtime/mesa.log. Khi doctor báo thiếu WebGL2, tệp out/runtime/use-swiftshader bật tùy chọn Chromium --use-angle=swiftshader cho cả doctor và render. Kiểm tra lại phải thành công. Đây là cấu hình tương thích riêng cho G02. Gọi node trực tiếp sẽ bỏ qua cấu hình này.
- Script của tác giả tải thư viện âm thanh vào kit/audio/lib đã được Git bỏ qua. Không cần khóa ElevenLabs cho G02. Không phát hành riêng các tệp Mixkit.
- Smoke test dùng một trình duyệt, hai luồng LP_NUM_THREADS và mẫu 3D langit-biru. Chờ vài phút trên CPU. Mỗi lần chạy dùng thư mục frames.* mới để tránh tái sử dụng ảnh cũ. Các PNG trung gian chiếm khoảng 65 MB mỗi lần. Chỉ dùng kết quả sau khi script kết thúc với mã 0 và in dòng xác nhận 20 khung hình khác nhau.

## Kết quả cục bộ

| Đường dẫn | Nội dung |
|---|---|
| out/g02/frame.png | Ảnh gốc tại 0,85 giây |
| out/g02/smoke.mp4 | 2 giây, H.264, không tiếng |
| out/g02/ffprobe.json | Thông số luồng đã đếm frame |
| out/g02/frames.*/ | Chuỗi PNG mỗi lần chạy |

Thư mục out/ không được đưa lên Git. Xem [bản đồ thực thi](ENGINE_RUNTIME_MAP.md) để tra lệnh của tác giả.
