# HÓA RA · v0.3-2D-LOCKED

[Đặc tả gốc toàn kênh](hoara-channel-spec-v0-3-2d-locked.md) là chuẩn thiết kế hiện hành cho tập mới, kiểm tra và sửa tập cũ. [Policy](policy.json) chứa tham số cho công cụ. Khi có khác biệt, ưu tiên đặc tả gốc. Giữ các bước duyệt, kiểm chứng và quyền tài sản.

Ảnh và video chỉ hiện nội dung. Không in số trang, tên phần, chỉ số cảnh, mã tài sản, logo góc hay tag quy trình. Cho phép thuật ngữ, lời thoại và điều kiện so sánh. Nhãn nội dung gồm thuật ngữ, nguồn, “Cách nghĩ phổ biến” và “(mô phỏng)” khi dùng cyan. Nhãn cấu trúc chỉ nằm trong bản đặc tả.

Chọn một bố cục theo tri thức. A cho một trục nhân quả (45–90 giây), B cho đối chứng tách biến (90–135 giây), C cho phản biện giả thuyết (120–180 giây). Đây là thời lượng gợi ý. Khai báo inherit và EPISODE_SPECIFIC riêng. Mọi nhánh giữ cùng một phong cách 2D. Không suy ra PASS từ thiết kế đã khóa.

## Hook

Mở `0–4s` bằng hành động đời thường quen thuộc kèm thách thức tự kiểm tra hoặc câu hỏi ngắt nhịp (không chào hỏi rườm rà), cắt thẳng vào chi tiết gây tò mò trước khi giải thích; bắt buộc vượt **Mute Test 3s**.

Mute Test 3s bắt buộc. Tắt tiếng và chỉ xem ba giây đầu. Người xem mô tả được tình huống và điều cần tự kiểm tra hoặc câu hỏi.

## Nhân vật

Khóa nhất quán **1 bộ `A-LIEN` (5 PNG tách nền + lớp mí mắt SVG)** vừa trải nghiệm thật vừa dẫn khám phá (tùy chọn *host cue* góc nhỏ), có tối thiểu **1 nhịp phản ứng đời thường gần gũi** (bất ngờ, tự kiểm tra, bật cười nhẹ). Không nhân hóa não, tế bào hay cơ quan nội tạng.

Một LIÊN duy nhất, ít nhất một phản ứng. Không nhân hóa não, tế bào hoặc nội tạng.

## Cấu trúc

Ghép mạch khám phá 3 hồi (Tình huống → Cơ chế & đối chứng → Giải tỏa) với các phân đoạn ngắn có nhãn rõ; đổi trạng thái thị giác/thông tin mỗi `3–5s`. Chỉ thêm **1 dữ kiện mở rộng bất ngờ (`Verified Curiosity Bonus`)** sau *payoff* khi có nguồn `VERIFIED` khớp Claim Ledger.

Đánh dấu các lần đổi trạng thái trên timeline. Sau payoff chỉ tùy chọn thêm một Verified Curiosity Bonus khi nguồn VERIFIED khớp đúng claim trong Claim Ledger. Thiếu bằng chứng thì cắt bonus.

## Cơ chế

**100% 2D Vector Cutaway / SVG thuần**: nhãn thuật ngữ, mũi tên nén/xả (`A-UI-ARROW`), nút gạt trạng thái (`A-UI-CTRL`), khung phóng to đơn hoặc cụm 2–4 vòng (`A-UI-PIP`) và khung so sánh A/B chung `viewBox`. Dùng `amber #E9AC43` trên nền `navy #334E68` cho điểm biến đổi/bất ổn; vượt **Squint Test 1s**.

Squint Test 1s trên điện thoại. Cyan chỉ dùng với nhãn (mô phỏng). Không minh họa loang thành vết nứt mô.

## Xung đột

Dẫn dắt bằng **tiến triển nhân quả thực tế** kết hợp **giả thuyết cũ → phản biện → cơ chế hiện tại** (trạng thái nền → tác động → đối chứng tách riêng từng biến → điểm lật/re-hook thứ hai); không phóng đại thành báo động đỏ giả.

Chỉ rõ biến thay đổi, các điều kiện giữ nguyên và quan sát làm đổi cách hiểu. Không phóng đại thành thảm họa hay tạo báo động đỏ giả.

## Camera

Chuyển đổi theo **mục đích nhận thức**: *Close-up* đồng cảm ở Hook → **chuyển cảnh chữ ký `A-TRANS-ZOOM` (vòng kính tròn `24f`)** vào `W04` → khung `SVG` khóa tĩnh khi đọc nhãn hoặc so sánh đối chứng A/B.

Kiểm tâm kính, không có frame đen hoặc phụ đề trong chuyển cảnh. Giữ khung tĩnh khi đọc nhãn hoặc so A/B.

## Âm thanh

Voice nữ `vi-VN` tự nhiên, thân thiện (`2.6–3.2 tiếng/giây`, nhấn nhá và nghỉ `~0.3s` trước *HÓA RA*); BGM chuyển pha (`ducking ~-16 dB` dưới voice) và **SFX cơ học/UI phi sinh học** đồng bộ sát sự kiện (`±1 frame`: ngắt gõ phím, *plink*, *lens_click*, *whoosh*, *click*, *rewind*, *soft_alert*) — cấm giả tiếng sinh lý không có thật.

Đo tốc độ theo tiếng, kiểm khoảng nghỉ và độ chênh giữa nhạc với lời. So khung hình của từng sự kiện với điểm phát SFX, mục tiêu ±1 frame.

## Kết thúc

Chừa khoảng nghỉ ngắn trước khoảnh khắc **HÓA RA** để khép tròn vòng lặp với cảnh mở bằng 1 câu chốt đọng, kèm giới hạn khoa học/gợi ý áp dụng và **1 câu hỏi tự quan sát hoặc hỏi lại đúng 1 thuật ngữ cốt lõi** (tương tác tùy chọn, không ép like/sub).

Trả lời câu hỏi mở, không ép tương tác. Nếu hỏi thuật ngữ, chỉ hỏi đúng một thuật ngữ.
