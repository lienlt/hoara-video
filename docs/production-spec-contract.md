# Hợp đồng spec
Xem episodes/demo/spec.md và contracts/production-spec.json. Dùng JSON hoặc một khối json duy nhất trong Markdown. Văn xuôi ngoài khối chỉ dùng thuyết minh. Trường thừa, khóa lặp và giá trị ngoài schema gây lỗi.

size theo pixel chẵn, fps nguyên, frames là số khung của shot. Hai bộ camera [x,z,scale] lần lượt chỉ tâm và chiều cao khung trực giao đầu và cuối. light là công suất đèn vùng. title nhận text tối đa 18 ký tự. Cue bắt đầu theo frame tuyệt đối từ 0, gain là hệ số tuyến tính. IR thêm start, version, frames tổng, context và danh sách capability. Chưa hỗ trợ graph tùy ý, narrative beats, retention, VFX hoặc file thoại ngoài.
