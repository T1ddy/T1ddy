# Cách làm clip "Quán Cóc" (nét mực meme, hai góc máy)

Clip mẫu: `tra-da.mp4` (2 giây, 1080x1920, 30 khung/giây). Vẽ hết bằng Python, không dùng AI tạo ảnh, không tốn credit.

## Công thức
1. **Một tình huống, hai câu thoại.** A hỏi một câu bình thường, B nhìn một nhịp rồi trả lời tỉnh bơ, trái với thứ đang bày ngay trước mặt. Mẫu: "Cho ly trà đá." / "Hết trà."
2. **Hai góc cố định, cắt thẳng.** Góc A nhìn ra khách, góc B nhìn vào người bán. Máy đứng yên. Clip dài thì khoảng 2 giây một cảnh.
3. **Nền đứng im, nhân vật mới động.** Lúc nói chỉ đổi miệng, chớp mắt, nhún 4-5 px. Đổi hình mỗi 3 khung (10 hình/giây).
4. **Im lặng một nhịp trước câu chốt** (khoảng 0,6 giây, có một cái chớp mắt).
5. **Clip dài: đổi lén một món ở nền** mỗi lần quay lại góc cũ, để người ta xem lại mà soi. (Clip mẫu 2 giây chưa có trò này.)

## Nét vẽ: nền phải cùng cây bút với nhân vật
- Nét đen mảnh, run, lâu lâu nảy một gai, góc hơi lố. Nền 2-3,4 px, đồ phía trước 3,6-4,4 px.
- Trắng đen, không tô màu phẳng. Chỗ tối thì quẹt zíc zắc.
- Chữ viết tay bằng `Canh.chu`, không dùng font máy.
- Nhân vật: mặt to nhìn thẳng, mắt người sụp mí lệch nhau, miệng bé, râu quẹt bậy. Ngu và meme, không sạch, không dễ thương.
- Đồ nền kể chuyện: dây điện rối, quần đùi phơi, bảng "Không bán chịu", thằn lằn, ảnh khách quen.

## File
| File | Việc |
|---|---|
| `canh_net.py` | Cây bút vẽ nền: `h` hình kín, `n` nét hở, `gach` quẹt bóng, `quet` rối, `chu` chữ tay |
| `cho_net_heo.py` | Con chó nón ngược, `ve(mieng, nham)` |
| `tra_da.py` | Cóc, heo, hai khung cảnh, nhịp, tiếng, xuất video |

Gõ dấu trong `chu`: viết dấu sau chữ. `` ` `` huyền, `'` sắc, `^` mũ, `_` nặng, `+` móc, `~` hỏi. Ví dụ `HE'^T TRA`.` là "HẾT TRÀ."

## Làm clip mới
1. Cài `numpy opencv-python-headless pillow` và `ffmpeg`.
2. Chép `tra_da.py` thành file mới. Sửa `pho`/`tuong` (nền), `quay_a`/`quay_b` (đồ phía trước), `frame` (nhịp và thoại), `tieng` (tiếng), tên file xuất.
3. Xem thử vài khung: `python3 <file>.py thu.png 4 52`. Soát chính tả và chữ có đè lên nhân vật không.
4. Xuất: `python3 <file>.py`. Clip mẫu dùng độ to -16 LUFS.

## Lưu ý
- Tiếng hiện là lầm bầm tự tạo. Muốn giọng thật thì tự thu rồi ghép.
- Chừa trống mép dưới và mép phải khi đăng Reels, nút của Instagram nằm ở đó. Clip mẫu có chữ "Mở 24/24" sát đáy, dễ bị che.
- Cách dựng học từ một reel của skratchling. Chỉ học cách làm, không chép nhân vật, tiệm, câu thoại hay chữ ký của họ.
