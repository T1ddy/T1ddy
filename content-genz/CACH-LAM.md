# Cách làm clip Gen Z với mèo bất lực

Mẫu: `muc-tieu-nam-moi.mp4` (36,5 giây, 1080x1920, 24 hình/giây, không giọng).

## Công thức nội dung

1. Chọn một chuyện ai cũng dính, chia thành 4-5 ý ngắn.
2. Mỗi ý: thẻ tiêu đề nói điều mình muốn, cảnh vẽ cho thấy thực tế, rồi bút đỏ gạch tiêu đề.
3. Vai cố định: mèo trắng đen là "mình" (bất lực), con đội nón là "cuộc đời" (thản nhiên lấy đồ, đội lên nón).
4. Dán nhãn chữ lên đồ vật: tô mì là "lương tháng này", con đội nón là "sale 1.1".
5. Kết bằng câu hỏi trả lời được bằng một con số.

## Góc quay

- Dolly in: `dolly(t)`. Mỗi lớp có độ sâu riêng (tường 3.4, sofa 2.7, nhân vật 1.8, ghế 1.35), vật gần phóng nhanh hơn. Dùng cho mở đầu và lúc cần nhìn vào mắt.
- Dolly zoom: nền thu nhỏ, mặt giữ nguyên cỡ. Dùng cho lúc hoảng.
- POV: hai tay mèo ôm điện thoại (`hold`), mí mắt mở khép (`lids`); hoặc nhìn từ đồ vật ngược lên (trong tô mì).
- Cứ 2-4 giây đổi cảnh hoặc góc. Khung đầu có tiêu đề ngay, không mở từ màn đen.

## Tệp

| Tệp | Việc |
|---|---|
| `clip.py` | cảnh, mốc thời gian `S`, máy quay, chữ dán, đạo cụ POV |
| `am_clip.py` | nhạc và tiếng động, đọc mốc từ `S` |
| `xuat.sh` | xuất MP4, khoảng 5 phút trên máy 4 nhân |
| `muc_tieu.py` | bộ 6 ảnh lướt cùng chủ đề |
| `../meo-bat-luc/rig.py`, `nen.py`, `tieng.py` | nhân vật, phòng trọ, bộ tiếng |

## Các bước

1. Cài `numpy pillow opencv-python-headless`, có sẵn `ffmpeg`.
2. Sửa mốc `S` và từng cảnh trong hàm `frame` của `clip.py`.
3. Xem thử: `python3 clip.py still 0 60 120`, mở `tmp/bang-clip.png`. Soi chữ bị che, tay che màn hình, nhãn đè mắt.
4. Chỉnh `am_clip.py` theo cảnh mới, rồi chạy `bash xuat.sh`.
5. Xem lại hình trải đều cả clip và bật loa nghe trước khi đăng.
6. Khi đăng TikTok, bật nhãn nội dung AI.
