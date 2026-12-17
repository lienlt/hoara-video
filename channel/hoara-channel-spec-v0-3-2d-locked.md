# ĐẶC TẢ TOÀN KÊNH HÓA RA — v0.3-2D-LOCKED

* **Mã tài liệu:** `HOARA-CHANNEL-SPEC-v0.3-2D-LOCKED`
* **Ngày khóa:** `2026-12-17`
* **Trạng thái:** `CHANNEL_SPEC_LOCKED / DESIGN_ONLY` *(Chuẩn thiết kế toàn kênh đã khóa; mọi asset thực tế vẫn giữ trạng thái `PROTOTYPE_REQUIRED` hoặc `MISSING` cho đến khi kiểm định trong repo.)*
* **Nguồn đối chuẩn tổng hợp:** 6 video tham chiếu — *AumSum* (`Why do we Sneeze?`, `How exactly do we Cough?`, `Why do we faint?`) & *Dr. Binocs / Peekaboo Kidz* (`Why Do We Hiccup?`, `Why Do We Sneeze?`, `Why Do We Yawn?`) + rà soát bản mẫu `HOARA-HR-A-20261217-H01`.
* **Nguyên tắc bản sắc:** Chỉ kế thừa nguyên lý thiết kế; không sao chép mascot, chuyển cảnh, câu cửa miệng hay nhạc nền của kênh tham chiếu.

---

## 1. Khóa kỹ thuật & Tuyến sản xuất (`2D Editorial Vector Stack`)

| Hạng mục | Giá trị khóa |
| --- | --- |
| Tỷ lệ & Độ phân giải | `1080×1920` (`9:16`) |
| Frame rate & Thời lượng | `30/1 fps`, chuẩn `[start, end)` |
| Âm thanh | `48 kHz` (`1 frame = 1600 sample`), kiểm tra đơn âm (`mono`), mục tiêu `-14 LUFS`, `true peak ≤ -1 dBTP` |
| Không gian màu đầu ra | `Rec.709` |
| Vùng an toàn `9:16` | `left: 0.10` (`108px`), `right: 0.10` (`108px`), `top: 0.10` (`192px`), `bottom: 0.18` (`346px`) |
| Typography | `Be Vietnam Pro` (phụ đề tối đa 2 dòng, tương phản `WCAG >= 7:1`) |
| Tuyến sản xuất duy nhất | **Remotion + React/SVG/CSS thuần + bộ PNG tách nền cho LIÊN**. **Cấm** WebGL, Three.js, mesh 3D, rig xương 3D phức tạp và cấm `Math.random()` (chỉ dùng seed cố định nếu có texture/grain nhẹ). |

### Bảng màu nhận diện toàn kênh

| Vai trò màu | Mã hex | Quy tắc sử dụng |
| --- | --- | --- |
| Nền chính (Ivory) | `#F6F4ED` | Nền `W02`, nền thẻ giải thích, nền `Endcard` |
| Chữ & đường trục (Navy) | `#334E68` | Văn bản, viền HUD, trục cơ chế, tương phản cao trên nền Ivory |
| Nhân vật & bối cảnh phụ (Sage) | `#8FAF9C` | Áo LIÊN, đồ nội thất nền dịu không tranh chú ý |
| Tóc & điểm ấm (Auburn) | `#925B48` | Tóc bob LIÊN, chi tiết nhận diện ấm |
| Màu nhấn biến đổi / bất ổn (Amber) | `#E9AC43` | Đánh dấu vùng bất ổn định, chớp chưa kín, điểm lật hoặc nhãn cảnh báo nhẹ (không dùng đỏ máu/báo động giả) |
| Chất lỏng / lớp phủ định tính | Cyan nhạt (`tint`) | Chỉ dùng kèm nhãn `(mô phỏng)`, không dùng làm thước đo bệnh lý |

---

## 2. Khóa 1 Style lõi + 3 Chế độ bố cục (`Knowledge Mode Router`)

Toàn kênh cố định **1 phong cách thị giác duy nhất** (*2D Editorial Vector + PNG LIÊN tách nền*) để giữ nhận diện 1 giây trên feed `9:16` và tối ưu chi phí dựng code. Chỉ thay đổi **chế độ bố cục** theo bản chất tri thức:

| Chế độ | Khi nào dùng | Thời lượng gợi ý | Thành phần cơ chế chủ đạo |
| --- | --- | --- | --- |
| **Mode A — 1 trục nhân quả** | Phản xạ, áp suất, van đóng/mở rõ ràng (ho, nấc, nghẹn...) | `45–90s` | Chuỗi 4–5 bước + `A-UI-ARROW` (nén/xả) + `A-UI-CTRL` (nút gạt 2–3 mức) |
| **Mode B — Đời thường & đối chứng A/B** | Hiện tượng cần tách biến để thấy khác biệt (khô mắt, thói quen...) | `90–135s` | 3 hồi + wrapper đối chứng xếp dọc (`A-DUAL-2D`) + nhấn `amber #E9AC43` |
| **Mode C — Giả thuyết cũ → Phản biện** | Chủ đề nhiều lời đồn hoặc khoa học chưa ngã ngũ (ngáp, chuột rút...) | `120–180s` | 5 bước cố định: Giới hạn mở → Giả thuyết cũ → Phản biện `VERIFIED` → Cơ chế hiện tại → *HÓA RA* + `Verified Curiosity Bonus` |

---

## 3. Bảng 8 năng lực cốt lõi toàn kênh (`v0.3-2D`)

| Năng lực | AumSum (3 tập) | Dr. Binocs (3 tập) | HÓA RA v0.3-2D (Chuẩn khóa toàn kênh) |
| --- | --- | --- | --- |
| Hook | Biến cố vật lý / Q&A tức thì / Tiêu đề 0s | Skit lặp lại với Kitty | Mở `0–4s` bằng hành động đời thường quen thuộc kèm thách thức tự kiểm tra hoặc câu hỏi ngắt nhịp (không chào hỏi rườm rà), cắt thẳng vào chi tiết gây tò mò trước khi giải thích; bắt buộc vượt **Mute Test 3s**. |
| Nhân vật | Nhà thám hiểm / hình tròn hài | Host + Kitty + cậu bé áo sọc tái sử dụng | Khóa nhất quán **1 bộ `A-LIEN` (5 PNG tách nền + lớp mí mắt SVG)** vừa trải nghiệm thật vừa dẫn khám phá (tùy chọn *host cue* góc nhỏ), có tối thiểu **1 nhịp phản ứng đời thường gần gũi** (bất ngờ, tự kiểm tra, bật cười nhẹ). Không nhân hóa não, tế bào hay cơ quan nội tạng. |
| Cấu trúc | 1 trục nhân quả gọn (`31–104s`) | 5 bước cố định (Skit → Cơ chế → Phản biện → Trivia → Đố) | Ghép mạch khám phá 3 hồi (Tình huống → Cơ chế & đối chứng → Giải tỏa) với các phân đoạn ngắn có nhãn rõ; đổi trạng thái thị giác/thông tin mỗi `3–5s`. Chỉ thêm **1 dữ kiện mở rộng bất ngờ (`Verified Curiosity Bonus`)** sau *payoff* khi có nguồn `VERIFIED` khớp Claim Ledger. |
| Cơ chế | 3D vi mô + nút vặn/van đóng mở 2D | Sơ đồ phẳng + PiP đa vòng tròn | **100% 2D Vector Cutaway / SVG thuần**: nhãn thuật ngữ, mũi tên nén/xả (`A-UI-ARROW`), nút gạt trạng thái (`A-UI-CTRL`), khung phóng to đơn hoặc cụm 2–4 vòng (`A-UI-PIP`) và khung so sánh A/B chung `viewBox`. Dùng `amber #E9AC43` trên nền `navy #334E68` cho điểm biến đổi/bất ổn; vượt **Squint Test 1s**. |
| Xung đột | Nén – xả vật lý & hiểu lầm nhanh | Vấn đề đời thường & giả thuyết cũ sai | Dẫn dắt bằng **tiến triển nhân quả thực tế** kết hợp **giả thuyết cũ → phản biện → cơ chế hiện tại** (trạng thái nền → tác động → đối chứng tách riêng từng biến → điểm lật/re-hook thứ hai); không phóng đại thành báo động đỏ giả. |
| Camera | Điện ảnh, macro, POV (hoặc 2D tĩnh ở Short) | Góc tĩnh + 1 chuyển cảnh *Zoom in* cố định | Chuyển đổi theo **mục đích nhận thức**: *Close-up* đồng cảm ở Hook → **chuyển cảnh chữ ký `A-TRANS-ZOOM` (vòng kính tròn `24f`)** vào `W04` → khung `SVG` khóa tĩnh khi đọc nhãn hoặc so sánh đối chứng A/B. |
| Sound | SFX nén/xả dẫn nhịp + voice gọn | Voice cá tính + foley hoạt hình | Voice nữ `vi-VN` tự nhiên, thân thiện (`2.6–3.2 tiếng/giây`, nhấn nhá và nghỉ `~0.3s` trước *HÓA RA*); BGM chuyển pha (`ducking ~-16 dB` dưới voice) và **SFX cơ học/UI phi sinh học** đồng bộ sát sự kiện (`±1 frame`: ngắt gõ phím, *plink*, *lens_click*, *whoosh*, *click*, *rewind*, *soft_alert*) — cấm giả tiếng sinh lý không có thật. |
| Kết thúc | Khép vòng cảm xúc hoặc cắt gọn | Câu hỏi 1 thuật ngữ + CTA | Chừa khoảng nghỉ ngắn trước khoảnh khắc **HÓA RA** để khép tròn vòng lặp với cảnh mở bằng 1 câu chốt đọng, kèm giới hạn khoa học/gợi ý áp dụng và **1 câu hỏi tự quan sát hoặc hỏi lại đúng 1 thuật ngữ cốt lõi** (tương tác tùy chọn, không ép like/sub). |

---

## 4. Đặc tả chuyển cảnh chữ ký (`A-TRANS-ZOOM`)

* **Ý tưởng nhận diện:** Phóng xuyên qua **tròng kính tròn của LIÊN** (`W02 → W04` khi `direction: "in"`, đảo ngược `W04 → W02` khi `direction: "out"`).
* **Cơ chế code:** Thuần `SVG <clipPath><circle/></clipPath>` + CSS transform, **không** cần dolly 3D.

| Khoảng frame (`30 fps`) | Hình ảnh & Chuyển động | Đường cong / Màu | SFX (`48 kHz`) |
| --- | --- | --- | --- |
| `f0–f6` (`0.00–0.20s`) | Khóa tâm vào 1 tròng kính LIÊN `(cx, cy)`; vòng HUD mảnh ôm sát gọng | `easeOut`, viền `navy #334E68` + 2 vạch `amber #E9AC43` | `lens_click` tại `f0` |
| `f6–f14` (`0.20–0.47s`) | Mặt nạ hình tròn mở rộng `scale 1x → 14x`, chuyển mượt từ `W02` sang `W04` | `cubic-bezier(0.65, 0, 0.35, 1)` | Filtered `whoosh`, đỉnh ở `f12` |
| `f14–f20` (`0.47–0.67s`) | `W04` hiện rõ đúng cùng tâm `(cx, cy)`, không có frame đen; vạch ngắm xoay nhẹ `12°` | *Opacity* `W04`: `0 → 1` | `low_tick` gọn tại `f18` |
| `f20–f24` (`0.67–0.80s`) | Vòng ngắm mờ về `0%` hoặc thu thành `A-UI-PIP` để nhường toàn bộ chú ý cho cơ chế | `easeOut`, không đặt phụ đề lên 24 frame này | `soft_chime` tùy chọn tại `f20` |

```ts
export interface SignatureZoomProps {
  direction: "in" | "out";            // "in": W02 -> W04 | "out": W04 -> W02
  durationFrames: 24;                 // chuẩn 0.8s @ 30fps (18–30f nếu cần khớp audio)
  anchor: { cx: number; cy: number }; // tọa độ chuẩn hóa [0..1] tâm kính / mục tiêu W04
  reticleMode: "fade" | "morph_to_pip";
  accentColor?: "#E9AC43";
  audioCueId?: "sfx_zoom_lens_v1";
}
```

---

## 5. Bảng tài sản 2D dùng chung (`SHARED ASSET REGISTRY`)

Mọi bản đặc tả tập mới khai báo `inherit: [SHARED_IDS]` + danh sách `EPISODE_SPECIFIC` riêng của tập đó.

| Logical ID | Định dạng chuẩn | Thành phần / Cách tạo | Tham số điều khiển bằng code | Trạng thái |
| --- | --- | --- | --- | --- |
| `A-LIEN` | `5 × PNG/WebP` alpha sạch (`1080×1920`) + `SVG eyelid` | Tạo 1 lần bằng AI Image (đồng nhất seed, vai/cằm và tâm kính `(cx, cy)`): `typing`, `pause`, `observe`, `smile`, `point` | `pose`, `breathe_scaleY`, `flip_x`, `eyelid_q` `[0..1]`, `host_cue` | `PROTOTYPE_REQUIRED` |
| `A-OFFICE` | `SVG / React` (3 lớp phẳng) | Tường `ivory` → bàn + laptop `navy/sage` → ô trống `prop_slot` | `prop_slot`, `mood` (`day`, `focus`, `warm_end`) | `PROTOTYPE_REQUIRED` |
| `A-TRANS-ZOOM` | `SVG <clipPath>` + CSS | Component chuyển cảnh chữ ký `24f` dùng cả `in` và `out` | `SignatureZoomProps` | `PROTOTYPE_REQUIRED` |
| `A-UI-SUB` | `HTML/SVG` (`Be Vietnam Pro`) | Phụ đề tối đa 2 dòng + thẻ tiêu đề + `Endcard` nguồn | `text`, `start_f/end_f`, `source_ref` | `PROTOTYPE_REQUIRED` |
| `A-UI-LABEL` | `SVG` | Thẻ nhãn thuật ngữ + đường nét đứt + chấm neo | `label`, `anchor {x,y}`, `accent` | `PROTOTYPE_REQUIRED` |
| `A-UI-CTRL` | `SVG` | Thanh trạng thái / nút gạt 2–3 mức (*Bình thường / Chậm / Chưa kín*) | `states[]`, `active_index`, `highlight_amber` | `PROTOTYPE_REQUIRED` |
| `A-UI-ARROW` | `SVG <path>` | Mũi tên lực / dòng khí / nén – xả áp suất (`strokeDashoffset`) | `from/to`, `direction`, `intensity_qualitative` | `PROTOTYPE_REQUIRED` |
| `A-UI-PIP` | `SVG <clipPath>` hình tròn | Khung phóng to (1 vòng hoặc cụm 2–4 vòng đa cơ quan) | `slot_count`, `children`, `label` | `PROTOTYPE_REQUIRED` |
| `A-VOICE-REF` | `WAV 48 kHz` + `JSON` | Giọng nữ `vi-VN` (`2.6–3.2 tiếng/giây`, nghỉ `0.3s` trước *HÓA RA*) | `take_wav`, `word_timestamps` | `MISSING` |
| `A-SOUND-KIT` | `WAV 48 kHz` | SFX phi sinh học: `key_stop`, `plink`, `lens_click`, `whoosh`, `rewind`, `soft_alert`, `motif_hoara` | `cue_id`, `onset_sample` (`±1 frame`) | `MISSING` |

### Mẫu tài sản riêng tập `H01` (Khô mắt — bản 2D)

| Logical ID | Định dạng 2D | Cấu tạo | Tham số khóa định tính |
| --- | --- | --- | --- |
| `A-EYE-2D` | `SVG` cắt dọc phẳng | 4 layer: giác mạc (Bezier tĩnh), đồng tử/mống, mí trên (`q`), mí dưới cố định | `upper_lid_q ∈ [0..1]`, `show_cutaway` |
| `A-FILM-2D` | `SVG <path>` + `<mask>` | Dải cyan nhạt bám giác mạc; chuyển loang + viền `amber` khi bất ổn (không vẽ nứt mô) | `state` (`"uniform" \| "patchy"`), `wipe_progress` |
| `A-DUAL-2D` | Wrapper React xếp dọc | 2 bản sao `A-EYE-2D` + `A-FILM-2D` chung `viewBox`, chỉ khác đúng 1 prop | `mode` (`"timing" \| "closure"`), `b_max_q = 0.7`, `reset_signal` |

---

## 6. Khuôn kịch bản chuẩn cho chủ đề chưa ngã ngũ (`MYTH_REBUTTAL_TEMPLATE`)

1. **Giới hạn mở (`Claim Ledger`):** Nói rõ nếu hiện tượng đa nguyên nhân hoặc chưa có một lời giải duy nhất.
2. **Giả thuyết cũ phổ biến (`S0`):** Gọi đúng cách nghĩ quen thuộc của người xem (gắn nhãn `"Cách nghĩ phổ biến"`, không mỉa mai).
3. **Phản biện `VERIFIED`:** Đưa bằng chứng chứng minh lời giải cũ *chưa đủ* để mở khoảng trống tò mò.
4. **Cơ chế hiện tại:** Kích hoạt `A-TRANS-ZOOM` → `W04`; trực quan hóa bằng `A-UI-CTRL` / `A-UI-ARROW` / `A-DUAL-2D`, tô `amber` ở điểm sai lệch.
5. **HÓA RA & ranh giới mở (`S1`):** Chốt 1 câu dễ nhớ + gợi ý thực tế/lưu ý đi khám (nếu là sức khỏe) + 1 câu hỏi tự kiểm tra tùy chọn.

---

## 7. Phối âm 5 pha & 5 chốt nghiệm thu trước xuất bản

* **Phối âm 5 pha (`48 kHz`):** Tò mò (Hook ngắt âm + `plink`) → Khám phá (`~88 BPM` pluck/pad nhẹ + `whoosh`) → Tập trung / Bất ổn (BGM hạ mật độ + tích tắc UI nhẹ) → Đối chứng / Cú lật (`slide-in`, `rewind`, `soft_alert`) → *HÓA RA* & Kết (nghỉ `0.3s` → `motif_hoara` → fade out). BGM ducking `~-16 dB` dưới giọng đọc.
* **5 chốt nghiệm thu bắt buộc:**
  1. **Claim Ledger:** Mọi lời kể, nhãn và `Verified Curiosity Bonus` đều có nguồn; cấm con số, tỷ lệ % hay chẩn đoán giả.
  2. **Mute Test 3s:** Tắt tiếng vẫn hiểu tình huống và câu hỏi mở ở `0–3s`.
  3. **Squint Test 1s:** Nhìn lướt trên điện thoại vẫn phân biệt ngay bên A và bên B hoặc vùng nhấn `amber`.
  4. **Nhịp lời & Safe Zone:** Tốc độ lời `vi-VN` đạt `2.6–3.2 tiếng/giây`; toàn bộ chữ/nhãn nằm gọn trong safe zone `9:16`.
  5. **Kỹ thuật âm & video:** Không WebGL/3D, kiểm tra đơn âm (`mono`), `-14 LUFS`, `true peak ≤ -1 dBTP`, SFX lệch tối đa `±1 frame`.

---

## 8. Thứ tự Prototype mở khóa sản xuất

1. **`PT-RIG-01`:** Tạo 5 ảnh PNG tách nền đồng nhất cho `A-LIEN` (cùng tọa độ tâm kính) + lớp mí SVG + `A-OFFICE` 3 lớp phẳng.
2. **`PT-TRANS-01`:** Dựng clip `24 frame` (`0.8s`) cho `SignatureZoom` (`in` & `out`) và đồng bộ 3 SFX phi sinh học.
3. **`PT-SVG-01`:** Dựng `A-UI-LABEL`, `A-UI-CTRL`, `A-UI-ARROW`, `A-UI-PIP` rồi kiểm thử thẳng trên `H01` (`A-EYE-2D`, `A-FILM-2D`, `A-DUAL-2D`).
4. **`PT-AUDIO-01`:** Thu voice WAV nữ `vi-VN` thật, đo word alignment, ducking `-16 dB` và loudness `-14 LUFS`.