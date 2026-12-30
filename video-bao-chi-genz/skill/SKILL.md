---
name: meo-ua-alo
description: Làm video dọc 9:16 có con mèo đeo kính kể tin thật bằng giọng Gen Z, kiểu vẽ tay của "Thời Báo Ủa Alo", nhạc lo-fi, khoảng 49 giây. Dùng khi người dùng muốn làm clip mới giống clip con mèo, giống clip lương 18K, tập mới của Mèo Ủa Alo, video giải thích tin tức hay luật bằng con mèo. Có sẵn mã nguồn Remotion chạy được ngay.
---

# Mèo Ủa Alo

Con mèo trắng đen đeo kính đọc một tin, nổi quạu, rồi dắt người xem hiểu tin đó bằng con số và ví dụ đời thường. `template/` là mã nguồn đầy đủ của tập "Làm thêm 18K/giờ, ổn không?" (49 giây). Tập mới giữ con mèo, nét vẽ, nhịp và nhạc; thay tin, số liệu và cảnh.

## Làm tập mới

1. Chép `template/` ra thư mục làm việc, chạy `npm install`. Cần Node, Python có numpy, và ffmpeg.
2. Tìm tin thật, kiểm chứng (xem phần Tin thật). Viết kịch bản dạng bảng: cảnh, chữ trên màn hình, mèo diễn gì. Đưa người dùng duyệt trước khi dựng.
3. Sửa file theo bảng dưới.
4. `bash scripts/xem.sh 30 192 640 900` để xem thử từng khung; xem ít nhất hai khung mỗi cảnh (lúc đang chuyển và lúc đã yên).
5. `bash scripts/xuat.sh ten-video` để xuất (khoảng 3 phút trên máy 4 nhân). `FRAMES=0-200` để xuất thử một đoạn.

| Muốn đổi | Sửa ở |
|---|---|
| Tít báo, tin nhắn bay ra, chữ "Khoan!", số liệu | `src/copyLuong.js` |
| Mốc thời gian từng cảnh, độ dài | `src/luong.json` (nhạc cũng đọc file này) |
| Lời và hình từng cảnh | `src/Luong.jsx`, `src/Extra.jsx` |
| Con mèo: nét mặt, tay, dáng | `src/Cat.jsx` |
| Trang báo mở đầu | `src/Page2.jsx`, nhịp ở `src/hook2.json` |
| Tên tờ báo | `src/masthead.js` |
| Nhạc, tiếng động | `tools/make_sound3.py` (`lofi` mặc định, hoặc `vui`) |

Chữ số trong lời thoại ở `Luong.jsx` và `Extra.jsx` có chỗ viết thẳng, không lấy từ `copyLuong.js`. Đổi tin thì tìm và sửa hết số cũ, rồi xem lại từng cảnh.

## Bố cục một tập

| Cảnh | Hàm | Việc của cảnh |
|---|---|---|
| Mở đầu, 0 đến 3,5 giây | `Page2` + `HeroCat` | Tít báo là một câu hỏi; tin nhắn dồn dập; mèo cưỡi bút gạch con số sai |
| Tin chính | `Calendar`, `NewYear`, `Window` | Nói rõ chuyện gì, từ ngày nào |
| Con số | `Wage` | Số to, cột so sánh đúng tỉ lệ |
| Tính thử | `Miss`, `Calculator` | Đổi con số ra tiền thật của người xem |
| Áp dụng cho ai | `Place` | Điều hay hiểu nhầm |
| Trường hợp khác | `Night` | Một tình huống đời thường nữa |
| Cần làm gì | `Contract`, `BackPay` | Việc cụ thể người xem làm được |
| Chốt | `End` | Nhắc lại câu hỏi, ghi nguồn, rồi nối về khung đầu để lặp |

Mỗi cảnh một ý. Người chưa đọc báo vẫn phải hiểu, nên nói rõ chuyện gì, ai, từ khi nào, trước khi đùa. Không cần đủ mọi cảnh; bỏ cảnh nào thì sửa cả mốc trong `luong.json` và dòng `Sheet` tương ứng.

## Con mèo

`<Cat f x y s keys={[{t, mood, arms, look, lean}]} />`: (x, y) là chỗ đặt chân. Mỗi `key` là một dáng; mèo tự nhún, chớp mắt rồi bật sang dáng mới, tay và đuôi tới sau.

- `mood`: `ok`, `happy`, `wow`, `mad`, `think`, `cry`, `sleepy`.
- `arms`: `[[vai, khuỷu], [vai, khuỷu]]` theo độ; 0 là buông, 130 là giơ cao. `look`: `[-1..1, -1..1]`. `lean`: độ nghiêng.
- `sticker` thêm viền trắng, dùng trên nền đen. `phone` cho mèo cầm điện thoại. `walk` để đi bộ.
- Mèo luôn nhìn về thứ đang được nói tới, và đổi dáng khoảng mỗi giây.
- Mèo chỉ có đen, trắng, xám; mắt đen đặc; luôn đeo kính và nơ.

## Để không bị máy móc

- Không cho mọi thứ xuất hiện cùng lúc hay cùng một kiểu. Có lấy đà, có nảy, có chi tiết tới trễ. Dùng `spr`, `ring`, `at`, `boil` trong `Page2.jsx`.
- Trang mới vào mỗi lần một cách: `how="swing"` rơi đung đưa, `how="pull"` mèo kéo vào, hoặc đập từ các hướng.
- Bọc đồ vật trong `<Hand>` để có nét tay run. Mỗi `<Hand>` cần số `k` riêng.
- Mọi chuyển động tính từ số khung hình `f`, không dùng `Math.random()` hay đồng hồ; cần ngẫu nhiên thì dùng `rnd`.
- Nhạc 120 nhịp một phút, một nhịp 15 khung: đặt mốc cảnh chia hết cho 15.

## Hình và chữ

Giấy `#ECE6D8`, mực `#17150F`, đen `#121212`, xanh chanh `#D4F53C`, đỏ `#E0341B`. Chữ viết tay Playpen Sans; tít báo Playfair Display. Chữ quan trọng tránh 120 px trên, 320 px dưới, 120 px bên phải, vì nút của TikTok và Reels che mất. Không dùng logo hay tên tờ báo có thật.

## Tin thật

- Số liệu phải có nguồn, ưu tiên văn bản gốc, rồi mới tới báo lớn. Ghi nguồn trong cảnh cuối và trong chú thích đầu `copyLuong.js`. Nguồn nào mâu thuẫn thì đừng đưa vào video, và nói cho người dùng biết.
- Kể lại bằng lời mới. Không chép nguyên văn, không dùng ảnh hay video của báo.
- Tình huống bịa để ví dụ thì ghi rõ là ví dụ. Không nêu tên quán hay người có thật trong ví dụ xấu.
- Không đùa trên tai nạn, thiên tai, người mất hay nạn nhân.
- Tập mẫu dùng số liệu Nghị định 399/2026/NĐ-CP, áp dụng từ 1/1/2027. Trước khi dùng lại, kiểm tra xem còn đúng không.

## Khi giao video

Viết ngắn, tiếng Việt, xưng mình và bạn. Nói đã đổi gì, số nào cần người dùng kiểm tra lại, và nếu không nghe được âm thanh thì nói thẳng.
