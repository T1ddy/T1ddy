---
name: clip-anh-mat
description: Làm clip dọc 9:16 dài 2-10 giây (TikTok, Reels, Shorts) kiểu meme vẽ tay, không thoại, nhân vật trắng đen diễn bằng ánh mắt trên nền màu, hài bựa cho Gen Z. Dùng khi người dùng muốn clip kiểu "Lốp dự phòng" hay "Quán Cóc", clip mèo liếc, clip giao tiếp bằng ánh mắt, biến tin tức hoặc trend thành clip hài ngắn, hay vẽ nhân vật và khung cảnh nét mực run. Vẽ bằng Python, không tốn credit tạo ảnh.
---

# Clip diễn bằng ánh mắt

Mẫu trong `code/`: `lop.py` (8 giây, "Lốp dự phòng"), `tran_chau.py` (8 giây, "Trân châu"), `tra_da.py` (2 giây, "Quán Cóc"). Xem nhanh `mau.jpg`.

## Quy trình
1. **Tìm ý.** Lấy tin hoặc trend đang nóng, đưa người dùng bảng: tin, nguồn, mèo diễn bằng mắt ra sao. Họ chọn rồi mới làm. Tin thật phải kiểm chéo và ghi nguồn, chưa mở được bài gốc thì nói rõ. Không đùa trên tai nạn, thiên tai, người mất.
2. **Nhân vật mới hoặc đổi mặt:** gửi ảnh xem trước rồi mới dựng video.
3. **Dựng**, soát vài khung, xuất, tự xem lại, gửi. Đăng lên mạng chỉ khi người dùng bảo đăng.

## Kịch bản 8 giây
| Giây | Cảnh | Mắt làm gì |
|---|---|---|
| 0-1,2 | Toàn cảnh, nhân vật chán đời, có tiếng động | Chớp, liếc xuống |
| 1,2-2,6 | Góc nhìn của nhân vật: thứ vừa xuất hiện | |
| 2,6-3,6 | Cận mặt, máy tiến vào | Trợn, đồng tử to long lanh, nhướng mày hai cái |
| 3,6-4,9 | Góc nhìn nhân vật: tin làm vỡ mộng, nhạc tắt ngúm | |
| 4,9-8 | Sát mặt rồi máy lùi ra lộ sự thật | Đơ, nhìn xuống, liếc nhau, nhìn người xem, chớp |

- Một ý, một cú lật. Cú lật phải nhìn là hiểu dù tắt tiếng.
- Chữ chỉ nằm trên đồ vật (tin nhắn, bảng hiệu), không lồng tiếng. Mỗi tin nhắn để ít nhất 0,9 giây cho kịp đọc.
- Đổi góc liên tục: toàn, POV, cận, máy tiến, máy lùi. Tránh quay thẳng một góc cả clip.
- Cài 1-2 chi tiết nhỏ ở nền cho người ta xem lại (tờ mục tiêu gạch đi viết lại, ai đó rình ngoài cửa sổ).

## Nét và màu
- **Nhân vật luôn trắng đen, chỉ khung cảnh có màu.** Màu nhận diện: vàng `#F6C43E`, đỏ `#DE4A34`, ngọc `#349E94`, nâu trà `#D67C28`, kem `#FDF0D0`.
- Nền và nhân vật phải cùng một cây bút: đen, mảnh, run, nảy gai, góc lố. Màu tô lệch nét vài px. Chữ viết tay bằng `Canh.chu`, không dùng font máy.
- Mặt ngu và meme: mắt người sụp mí, lệch nhau. Không sạch, không dễ thương, không kiểu nhãn dán. Không vẽ nước mắt.
- Nền đứng im, nhân vật đổi hình 10 lần/giây.

## Code
| File | Việc |
|---|---|
| `canh_net.py` | Vẽ cảnh. `h` hình kín (`mau=`), `n` nét hở, `to` tô màu, `gach` quẹt bóng, `quet` rối, `chu` chữ tay |
| `meo_cam.py` | Mèo liếc: `ve(nhin, mo, may, tai, to)` = hướng nhìn, độ mở hai mắt, nhướng mày, cụp tai, cỡ đồng tử |
| `cho_bam.py` | Chó nón ngược mắt bầm: `ve(nhin, mo)`. `MAU = True` giữ màu nón gốc |
| `meo_sua.py`, `cho_net_heo.py`, `tra_da.py` | Mèo con dính sữa, chó nón ngược, cóc và heo |
| `cho_may.py` | Chó con lông mày kẻ mặt đù: `ve(nhin, mo, may, xoay, to, dx, le)`, lông mày cử động rời, rớt được thành ria |
| `meo_gao.py` | Mèo mắt ngấn nước: `ve(ho, mo, nhin, may, meu)`. Mặc định ngậm miệng, chỉ gào (`ho=1`) ở cao trào |
| `tran_chau.py` | Clip 8 giây "Trân châu": quán rộng để máy lia, hai nhân vật diễn chung, ống hút |
| `lop.py` | Máy quay `dat(..., z=(phóng, tâm x, tâm y))`, các cảnh, tiếng, xuất |

Dấu trong `chu` gõ sau chữ: `` ` `` huyền, `'` sắc, `^` mũ, `_` nặng, `+` móc, `~` hỏi, `=` ngã. `LO^'P DU+_ PHO`NG` ra "LỐP DỰ PHÒNG". Chưa có chữ J, W, Z, dấu ă, và số 7, 8: thêm vào `CHU` trước khi dùng.

```bash
pip install numpy opencv-python-headless pillow      # cần thêm ffmpeg
cp -r <thư mục skill>/code lam-viec && cd lam-viec && cp lop.py clip_moi.py
python3 clip_moi.py thu.png 0 40 92 150 239           # xem thử vài khung
python3 clip_moi.py                                   # xuất, khoảng 1 phút; sửa tên file xuất trong code
```

## Soát trước khi gửi
- Đúng số giây, 1080x1920, khoảng -15 LUFS.
- Chính tả từng bảng chữ, không thiếu số hay dấu.
- Không gì che mắt nhân vật, kể cả tai, chân, song cửa. Máy lia không lòi viền đen.
- Chữ quan trọng không nằm sát đáy hay mép phải, nút của app che mất.
- Tiếng do code tạo. Claude không nghe được nên nhờ người dùng bật loa kiểm tra.

## Hashtag
Một câu hỏi để người ta bình luận (mẫu: "Bạn là lốp số mấy?"), 5-10 hashtag sát nội dung, có từ khóa của trend.

Không chép nhân vật, cảnh hay câu thoại của kênh khác.
