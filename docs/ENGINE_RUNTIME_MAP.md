# Bản đồ thực thi Motion Educator

Mốc G01 nằm trong [manifest](../UPSTREAM_MANIFEST.md). Các đường dẫn bên dưới tính từ [thư mục engine](../vendor/motion-educator/). Không có AGENTS.md trong checkout G01.

## Từ storyboard đến phim

Theo README.md, SKILL.md và references/{engine,motion,look,templates,review,sound,voice}.md, tác giả tạo phim trong workspace riêng bằng các lệnh dưới đây. Đây là hướng dẫn tra cứu, G02 không tạo phim mới.

```bash
node <skill>/kit/tools/new.mjs <workspace> <film-name> --template <key>
# Trong workspace của phim, sau khi viết storyboard
node kit/tools/storyboard.mjs films/NAME --png
# Sau khi kiểm định và duyệt storyboard, hoàn thiện phim và xem ảnh
node kit/tools/render.mjs films/NAME --stills 1.5,4.2
node kit/tools/render.mjs films/NAME
python3 kit/audio/mix.py films/NAME
node kit/tools/check.mjs films/NAME
```

Lệnh tổng hợp của tác giả là `node kit/tools/make.mjs films/NAME`. `voice.mjs` trong kit/audio nhận bản đọc và mốc từ qua `--take AUDIO --words WORDS` hoặc tạo qua ElevenLabs. Kiểm định phim gồm ảnh tổng hợp, khung đứng, so sánh mẫu và độ lớn âm thanh. Smoke test chỉ kiểm tra kỹ thuật.

## Đường đi của khung hình

1. Node ≥20 chạy kit/tools/render.mjs, tìm workspace chứa kit/engine/motion.js và phục vụ index.html qua HTTP cục bộ. Playwright điều khiển Chromium headless. Không cần Puppeteer.
2. examples/langit-biru/index.html tải GSAP và film.js. createFilm đọc dữ liệu storyboard, đợi font, tạo timeline GSAP tạm dừng. earth.js dùng stage3d.js, Three.js, WebGL2, shader và bản đồ NASA trong assets. Các lớp còn lại ở sky.js và lab.js.
3. clock.js kiểm soát thời gian. Renderer đợi __ready và ảnh tải xong, đưa timeline đến từng mốc rồi chụp qua Chrome DevTools Protocol. Mẫu có thể quy định màu, kiểu chữ, nhịp và hậu kỳ qua templates/<key>/template.json và look.css. G02 giữ nguyên lựa chọn của ví dụ.
4. Mặc định FFmpeg/libx264 mã hóa từng phân đoạn 4 giây ở 60 fps, ghép thành out/picture.mp4 không tiếng. Tùy chọn --only vẫn dựng các phân đoạn chưa có trong cache. G02 dùng --stills với 20 mốc cách nhau 100 ms rồi mã hóa chính các PNG đã hậu kỳ để giới hạn thời gian chạy.
5. mix.py dùng NumPy, FFmpeg và cues.json cho nhạc, hiệu ứng và giọng đọc. kit/audio/fetch.sh lấy Mixkit, kiểm SHA-256 và tạo foley. Không đưa tệp âm thanh rời vào Git.

## Phụ thuộc

package-lock.json v3 khóa GSAP 3.15.1, Three.js 0.170.0, @gltf-transform/core 4.5.1 và 18 gói Fontsource. Nhóm variable gồm DM Sans, Fraunces, Fredoka, Inter, JetBrains Mono, Manrope, Nunito, Sora và Space Grotesk. Nhóm còn lại gồm Bangers, Cabin Sketch, Caveat Brush, Cormorant Garamond, Instrument Serif, Kalam, Patrick Hand, Press Start 2P và Share Tech Mono. Playwright được cài riêng theo README vì không có trong lockfile.
