# Phong cách lookbook

Yêu cầu của chủ dự án: giữ nguyên hai nhân vật đã vẽ, còn lại theo các mục dưới.

| Mục | Cách làm trong `look.py` |
|---|---|
| Lấy trọn phom dáng | `cam()` luôn thấy từ tai tới chân, chỉ đổi cỡ và hướng |
| Phông nền tối giản | `studio()`: tường liền sàn, một vệt nắng, mỗi cảnh một tông trong `TONE`, tối đa một đạo cụ |
| Chuyển động có kiểm soát | máy đẩy hoặc trượt rất chậm, không rung |
| Cắt theo nhịp | 96 nhịp/phút, 24 hình/giây, 1 nhịp = 15 khung; mốc cảnh trong `SHOT` tính bằng nhịp |
| Tua nhanh/chậm | `ramp([(khung, tốc độ)...])`, đoạn nhanh có nhòe chuyển động |
| Chữ tối giản | một dòng nhỏ ở góc trên |
| Màu trầm, hạt phim | `grade()`: bão hòa 58%, đen nâng nhẹ, vầng sáng, hạt đổi theo từng khung |

Xem thử: `python3 look.py still 0 60 120` rồi mở `tmp/bang.png`. Xuất: `bash xuat.sh` (khoảng 7 phút trên 4 nhân).
