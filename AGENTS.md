# Quy trình HÓA RA

[HOARA V2.0 · Cinematic 3D](channel/README.md) áp dụng cho tập mới. Dựng bằng Blender Python, casting theo tập, giữ nhất quán trong tập. Không hiện tag kỹ thuật. Kiểm keyframe và đoạn thử trước render toàn tập. Chỉ khóa thiết kế. Chạy `python -m engine.channel_style` để đồng bộ context riêng đã giải nén.

Tra registry/capability-registry.json và components trước khi viết thêm. Chỉ dùng năng lực đã kiểm định trong đúng phạm vi. Cập nhật registry, hợp đồng và test khi thêm component.
Chạy validate, inspect-assets, compile, kiểm timeline, render --preview và qa --preview. Xem hình và nghe âm thanh trước render toàn tập, qa và export. Chạy scripts/smoke.sh trước PR. Không gắn nhãn chính thức cho TEST_FIXTURE.
