[Đặc tả chuẩn](hoara-cinematic-3d-v2.md) · [Policy](policy.json) · [Patterns](patterns.json)

# HÓA RA · Production Spec V2.0 · Cinematic Stylized 3D

Chuẩn cho tập mới và audit theo V2.0. Phạm vi DESIGN_ONLY. Giữ lịch sử, quyền và phê duyệt đúng phiên bản. Tập mới sử dụng duy nhất tuyến 3D. Khi có xung đột về dựng hình hoặc casting, dùng V2.0. Giữ nguyên Claim Ledger, Human Gate, Asset Gate và ranh giới thực thi.

## Định hướng nghệ thuật

Hoạt hình 3D cách điệu, hình khối mềm, vật liệu có chiều sâu, ánh sáng ấm – lạnh và viền sáng dịu. Giữ navy, ivory, sage và amber, motif âm thanh HÓA RA và giọng kể vi-VN ổn định toàn kênh. Tạo cảm giác không gian bằng tiền cảnh, chủ thể, hậu cảnh và bóng tiếp xúc. Chỉ thêm chuyển động môi trường khi có nguyên nhân. Nhãn và phụ đề dùng chữ Blender hoặc hậu kỳ FFmpeg.

## Tám tiêu chí

### HCS01 · Hook

Mở `0–4s` bằng hành động đời thường quen thuộc kèm thách thức tự kiểm tra hoặc câu hỏi ngắt nhịp (không chào hỏi rườm rà), cắt thẳng vào chi tiết gây tò mò trước khi giải thích; bắt buộc vượt **Mute Test 3s**.

Mute Test 3s bắt buộc. Tắt tiếng và chỉ xem ba giây đầu. Người xem mô tả được tình huống và điều cần tự kiểm tra hoặc câu hỏi.

### HCS02 · Nhân vật

Casting theo trải nghiệm, nghề, bối cảnh và hành động của từng tập. Giữ nhất quán từng người trong tập. Có ít nhất một phản ứng đời thường. Không nhân hóa não, tế bào hoặc nội tạng.

Đối chiếu khuôn mặt, vóc dáng, tóc, trang phục, giọng, đạo cụ và rig giữa các shot. Phản ứng phải đọc được khi tắt tiếng.

### HCS03 · Cấu trúc

Ghép mạch khám phá 3 hồi (Tình huống → Cơ chế & đối chứng → Giải tỏa) với các phân đoạn ngắn có nhãn rõ; đổi trạng thái thị giác/thông tin mỗi `3–5s`. Chỉ thêm **1 dữ kiện mở rộng bất ngờ (`Verified Curiosity Bonus`)** sau *payoff* khi có nguồn `VERIFIED` khớp Claim Ledger.

Đánh dấu các lần đổi trạng thái trên timeline. Sau payoff chỉ tùy chọn thêm một Verified Curiosity Bonus khi nguồn VERIFIED khớp đúng claim trong Claim Ledger. Thiếu bằng chứng thì cắt bonus.

### HCS04 · Cơ chế

Dựng cơ chế bằng mô phỏng hoặc mặt cắt 3D trong Blender. Đối chứng chỉ thay một biến, giữ hình học, tỉ lệ, thời gian, góc máy và ánh sáng tương đương. Dùng amber #E9AC43 trên navy #334E68 để nhấn điểm thay đổi.

Squint Test 1s trên điện thoại. Nhãn rõ, ghi mô phỏng khi cần. Không suy ra số đo từ hoạt hình hoặc vẽ tổn thương giả.

### HCS05 · Xung đột

Dẫn dắt bằng **tiến triển nhân quả thực tế** kết hợp **giả thuyết cũ → phản biện → cơ chế hiện tại** (trạng thái nền → tác động → đối chứng tách riêng từng biến → điểm lật/re-hook thứ hai); không phóng đại thành báo động đỏ giả.

Chỉ rõ biến thay đổi, các điều kiện giữ nguyên và quan sát làm đổi cách hiểu. Không phóng đại thành thảm họa hay tạo báo động đỏ giả.

### HCS06 · Camera

Cận cảnh hành động để tạo đồng cảm. Dùng dolly, tracking hoặc match cut có động cơ để đi từ đời thường vào cơ chế. Khóa macro hoặc orthographic khi đọc nhãn và đối chứng.

Ghi tiêu cự, điểm nét, trục nhìn, chuyển động và thời lượng theo shot. Độ sâu trường ảnh không che thông tin. Kiểm tra liên tục ở hai đầu chuyển cảnh.

### HCS07 · Âm thanh

Voice nữ `vi-VN` tự nhiên, thân thiện (`2.6–3.2 tiếng/giây`, nhấn nhá và nghỉ `~0.3s` trước *HÓA RA*); BGM chuyển pha (`ducking ~-16 dB` dưới voice) và **SFX cơ học/UI phi sinh học** đồng bộ sát sự kiện (`±1 frame`: ngắt gõ phím, *plink*, *lens_click*, *whoosh*, *click*, *rewind*, *soft_alert*) — cấm giả tiếng sinh lý không có thật.

Đo tốc độ theo tiếng, kiểm khoảng nghỉ và độ chênh giữa nhạc với lời. So khung hình của từng sự kiện với điểm phát SFX, mục tiêu ±1 frame.

### HCS08 · Kết thúc

Chừa khoảng nghỉ ngắn trước khoảnh khắc **HÓA RA** để khép tròn vòng lặp với cảnh mở bằng 1 câu chốt đọng, kèm giới hạn khoa học/gợi ý áp dụng và **1 câu hỏi tự quan sát hoặc hỏi lại đúng 1 thuật ngữ cốt lõi** (tương tác tùy chọn, không ép like/sub).

Trả lời câu hỏi mở, không ép tương tác. Nếu hỏi thuật ngữ, chỉ hỏi đúng một thuật ngữ.

## Từ ý tưởng đến bản dựng

- P0–P1. Chọn A nhân quả 45–90 giây, B đối chứng 90–135 giây hoặc C phản biện 120–180 giây. Ghi thay đổi nhận thức, nguồn, giới hạn khoa học, claim ID và trạng thái. Phản biện phải có bằng chứng VERIFIED. Giữ HG02 đúng phạm vi đã duyệt.
- P2. Đạo diễn lập storyboard, chọn diễn viên và thế giới theo tập. Chốt hồ sơ từng người với episode_id, character_id, turnaround, biểu cảm, tỷ lệ, vật liệu, tóc, trang phục, rig và phiên bản. Một nhân vật có thể trở lại khi phù hợp. Không bắt buộc cùng người giữa các tập.
- P3. Cho phép tài sản AI, thư viện có quyền hoặc dựng bằng code. Ghi nguồn, quyền thương mại, phiên bản, hash, định dạng, tỉ lệ và trạng thái từng tài sản. Kiểm topology, UV, vật liệu, biến dạng và tiếp xúc trước khi dùng. Ảnh concept chưa phải mesh hay rig. Tách tài sản dùng chung khỏi EPISODE_SPECIFIC.
- Dựng bằng Blender Python (bpy). Chọn EEVEE hoặc Cycles theo kiểm thử ánh sáng, độ nhiễu và thời gian render. Dùng xương, IK, hướng nhìn, nét mặt, chuyển động phụ của tóc và vải. Chỉ đồng bộ khẩu hình cho nhân vật đang nói theo audio đã chốt. Tách nhịp chuẩn bị, hành động, phản ứng và nghỉ. Diễn xuất dựa trên hành động thật.
- P4. Contract từng shot ghi frame [start,end), mục đích, claim, asset binding, nhân vật, pose đầu/cuối, hành động, điểm nhìn, tiếp xúc, đạo cụ, camera, tiêu cự, nét, ánh sáng, biến đối chứng, chuyển cảnh, voice, SFX, nhạc, tiêu chí nghiệm thu và blocker.
- Trước render toàn tập, kiểm keyframe ở đầu, điểm hành động và cuối, sau đó render thử đoạn có diễn xuất, tương tác môi trường và chuyển vào cơ chế. Xem ở tốc độ thật và trên điện thoại. Kiểm trượt chân, xuyên vật, nhấp nháy, mất nét, khẩu hình, tính đúng của mô phỏng. Lưu bằng chứng cho bốn prototype trong policy.json. Thiếu quyền, binding hoặc bằng chứng thì HOLD. Chỉ render toàn tập khi AG06 đạt.
- P5–P6. Dùng FFmpeg ghép, mix, xuất MP4 H.264/AAC. Dọc 1080×1920, Rec.709, 30 fps, 48 kHz, 1600 mẫu/frame, mục tiêu −14 LUFS, đỉnh tối đa −1 dBTP. Kiểm mono và vùng an toàn theo policy.json. Tối đa hai dòng phụ đề. Không in số trang, tên phần, mã cảnh, tag kỹ thuật hay logo góc lên ảnh và video. AG08 cần MP4 thật, HG04 cần duyệt trước phát hành. Chỉ ghi hiệu quả người xem khi có dữ liệu.

## Ví dụ H01

Một nhà thiết kế dừng tay trên bàn phím, nheo mắt và thử thay đổi độ sáng. Từ phản chiếu màn hình chuyển vào mặt cắt giác mạc. Hai mắt mô phỏng có cùng độ sáng và mức khép, chỉ khác nhịp chớp. Không gán tần suất giả. Trở về cửa sổ khi nhân vật nghỉ mắt. Đây là lựa chọn riêng của tập.

## Living Cutaway 3D

Đọc [G02–G04](intelligence/README.md). Ưu tiên F03. Định danh bộ phận, tách điều khiển mặt cắt khỏi thời gian vận hành. Nếu chọn F04 Lens Portal thì dùng đúng 24 frame, giữ neo và hỗ trợ chiều về. Khi dùng F05, chỉ thay một biến. Ghi ID kỹ thuật và trạng thái G04 vào hợp đồng shot. P, D, H là phân loại đầu vào. Đòi hỏi bằng chứng riêng trước khi công nhận chất lượng hoặc khả năng tái sử dụng.
