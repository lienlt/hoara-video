# Quy trình HÓA RA

[HOARA-CHANNEL-SPEC-v0.3-2D-LOCKED](channel/README.md) áp dụng cho mọi tập mới và audit. Chỉ khóa thiết kế. Mẫu 24 fps im lặng và các bài kiểm thử Blender cũ không đạt chuẩn xuất bản 30 fps. Khi có context riêng đã giải nén, chạy `python -m engine.channel_style` từ gốc repo để đồng bộ quy tắc.

Ảnh và video xuất không được hiện số trang, nhãn cấu trúc, mã cảnh, tag phần hay logo góc. Dùng channel/eye-assets.json khi dựng mắt và màng nước mắt.
Luồng LIÊN hiện dùng editorial/ với React SVG và năm PNG riêng. Dùng ./hoara render editorial. Các mẫu 3D chỉ để kiểm thử tương thích.
Áp dụng tám nhóm trong channel/README.md và channel/patterns.json cho mọi tập. Ghi bằng chứng Mute Test, Squint Test và Claim Ledger. Đọc context/00-MASTER-CONTEXT.md khi có và spec của tập. Kiểm tra quyền, phê duyệt góc và trạng thái rig trước sản xuất. Giữ HOLD khi thiếu đầu vào. Không đưa tài liệu riêng vào Git.

Tra registry/capability-registry.json và components trước khi viết thêm. Chỉ dùng năng lực đã kiểm định trong đúng phạm vi. Cập nhật registry, hợp đồng và test khi thêm component.
Chạy validate, inspect-assets, compile, kiểm timeline, render --preview và qa --preview. Xem hình và nghe âm thanh trước render toàn tập, qa và export. Chạy scripts/smoke.sh trước PR. Không gắn nhãn chính thức cho TEST_FIXTURE.
