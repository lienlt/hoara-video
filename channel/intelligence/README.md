# HÓA RA · Living Cutaway 3D · G02–G04

Bản đồ ứng viên do người dùng cung cấp, 17/12/2026. G02.txt có 12 hệ, mỗi hệ gồm bốn dòng miền theo thứ tự .1 đến .4, mỗi miền có sáu biến sau tên. G03.txt đánh số theo dòng, K001–K096. G04.csv đối chiếu từng mục với đường chạy của hoara-video. P là nguồn sản xuất, D là tài liệu hoặc ví dụ, H là giả thuyết theo bản nghiên cứu đầu vào. Chưa thẩm định độc lập mọi nguồn. Các mức này tách biệt với trạng thái triển khai.

## Cách quyết định theo shot

P0 ưu tiên Q07, Q02, Q06, Q03, Q11, Q10. P1 gồm Q05, Q09, Q08, Q04, Q01, Q12. Đây là thứ tự phát triển, không phải điểm đo chất lượng. Ghi trong contract các ID Q và biến cần cải thiện, K và nguồn, F, rủi ro, xử lý, bài T, tiêu chí, kết quả, frame bằng chứng, phiên bản và người duyệt. Chọn theo nhu cầu cảnh. Giữ nguyên ID công thức biên tập upstream.

Chốt ý đồ và timeline → tách nhân vật, môi trường, cơ chế, animation, camera, ánh sáng, hiệu ứng khoa học, chuyển cảnh, âm thanh → lắp theo phụ thuộc và thời gian chung → render → composite → duyệt hình, khoa học, chuyển động, tiếng. Kế thừa diện mạo kênh → thế giới → chuỗi cảnh → shot → nhân vật → composite. Ghi thay đổi ánh sáng theo shot. Khóa seed, timestep và cache khi có mô phỏng.

## Sáu tổ hợp

- F01 Living Character · K001/012/011/015/037/039. Cần mesh và rig theo tập. Thử biểu cảm ở ba góc, giữ hướng nhìn và điểm sáng. Ưu tiên tóc có rig, trang phục dễ kiểm soát. T01–03.
- F02 Living Diorama · K017/001/018/019/024/066. Cùng tỷ lệ, hình khối và palette. Chọn dấu vết sinh hoạt kể được chuyện, thay seed trong vùng hợp lệ. T04–05.
- F03 Living Cutaway · K041/045/051/055/056/066. Tách bộ phận, khoét có bề dày, bịt mặt cắt, ánh sáng riêng, giữ camera và trạng thái vận hành. Ba mức kiểm riêng gồm mặt cắt tĩnh, mở lớp động, mở và đóng khi cơ chế vẫn chạy. T06–08.
- F04 Lens Portal · K081/082/084/085/086/088. Khi dùng F04, khóa 24 frame ở 30 fps. Neo mắt, khẩu độ tròn, khớp target, camera, cấp độ và hướng nhìn. Lưu biến đổi để quay về. Không đảo thời gian vận hành. T10–11.
- F05 Parallel Reality · K087/019/084/080. Nhân bản cùng timeline, seed, camera, scale và điều kiện ban đầu. Chỉ một biến can thiệp. Kiểm diff đầu vào trước khi diễn giải kết quả. T12.
- F06 Invisible Trace · K073/074/075/076/080/070. Gắn nguồn và đơn vị, tích phân trường thay vì đường tùy ý, tách dữ liệu, hành vi và chỉ dẫn điện ảnh. T09/13. Màu chức năng phải có chú giải.

## Xung đột cần thử

| Tổ hợp | Xử lý |
|---|---|
| Cozy × chính xác | Cách điệu bề mặt, giữ cấu tạo và quan hệ |
| Diorama × vi mô | Chỉ mốc neo và cấp tỷ lệ |
| Cutaway × trong suốt | Kiểm depth, stencil và thứ tự render |
| DOF × chi tiết | Giữ nét vùng giải thích |
| Mật độ hạt × đọc hiểu | Giảm theo nhiệm vụ chú ý |
| Ánh sáng × mặt cắt | Đèn riêng cho mặt trong |
| Chibi × cơ học | Điều chỉnh rig và trọng tâm theo tỷ lệ |
| Palette × khoa học | Ưu tiên ngữ nghĩa dữ liệu |
| Portal × camera | Khớp trục, neo và chiều chuyển động |
| Vật lý × tái lập | Bước cố định, seed, cache |
| Tái dùng × đa dạng | Biến thiên có quy tắc |
| Chi tiết × retention | Một trọng tâm mỗi nhịp |

## Bài kiểm định, chưa cấp PASS đối chuẩn

| ID | Phép thử | Quan sát cần có |
|---|---|---|
| T01 | Character Turntable | Đúng tỷ lệ và nhận diện ở nhiều góc |
| T02 | Facial Performance | Biểu cảm chuyển tự nhiên |
| T03 | Prop Interaction | Tay không trượt hay xuyên vật |
| T04 | Living Room | Không gian sâu, thống nhất |
| T05 | Material Board | Phân biệt gỗ, gốm, vải, kính |
| T06 | Mechanism Cycle | Đúng trình tự, trở về trạng thái gốc |
| T07 | Dynamic Cutaway | Mặt cắt sạch suốt chuyển động |
| T08 | Living Cutaway | So vị trí và pha cả khi mở và đóng |
| T09 | Micro World | Cấu trúc và tỷ lệ có nguồn |
| T10 | Lens Portal | 24 frame không giật, thử chiều về |
| T11 | Scale Journey | Bảo toàn neo và hướng |
| T12 | Parallel Reality | Diff đúng một biến |
| T13 | Invisible Trace | Hướng và tốc độ khớp dữ liệu |
| T14 | Cinematic Shot | Bố cục, sáng, nét dẫn mắt |
| T15 | Audio-Visual Sync | So transient với cue, ±1 frame |
| T16 | Repeatable Render | Cùng đầu vào, so trạng thái và hash |

## Nguồn cần truy nguyên

- Blender Studio Production Pipeline, Vault, Sprite Fright (The Illusion of Simplicity) và Coffee Run. Kiểm rig tóc, độ bóng, điều khiển mắt, ánh sáng theo shot và file sản xuất.
- Jared Owen và Cutaway Labs. Đối chiếu cấu tạo, chuyển động, thứ tự mở lớp. Bear Story Making of, Spring, Living Diorama và Petit Planet cho môi trường. Không suy diễn shader gốc từ hình ảnh.
- XVIVO, Harvard, Micronauts, CellPACK, Mol*, Ludo’s Molecular Graphics Lab và Design Principles for Molecular Animation. Kiểm dữ liệu, hành vi và cách trình bày riêng biệt.
- Powers of Ten, Three.js Examples, Khronos glTF cho chuyển cấp và tài sản. ParaView 6.2, VTK, Veritasium cho trường dữ liệu và quan hệ nhân quả.

Chưa phân tích toàn bộ phim từng frame hoặc kiểm file sản xuất gốc. G04 chỉ tính module được gọi trong engine nội bộ. Tài liệu, vendor rời, tên repo và ảnh concept không đủ chứng minh. Không dùng tác phẩm tham chiếu làm tài sản. Chỉ nâng mức khi có đường chạy, file, review và bằng chứng tái dùng theo phạm vi cụ thể.

## G05

Xem [khảo sát nguồn và kế hoạch kiểm định](G05/README.md) trước khi đề xuất adapter hoặc nâng mức năng lực.
