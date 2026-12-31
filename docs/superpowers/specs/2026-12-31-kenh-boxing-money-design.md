# Thiết kế: kênh YouTube không lộ mặt về boxing và tiền bạc

Duyệt ngày 31/12/2026 ("Làm đi mỗi ngày 1 video"). Những chỗ ghi *(tự chọn)* là quyết định của Claude, bạn đổi lúc nào cũng được.

## Mục đích
Xây kênh tiếng Anh tiến tới $1.000/tuần. Đây là đích để đo, không phải lời hứa.

## Làm gì
- Kể chuyện tiền của võ sĩ boxing: kiếm bao nhiêu, mất vì đâu.
- Mỗi ngày đăng 1 video. *(tự chọn)* Một tuần gồm 2 video dài 8–10 phút và 5 Shorts 45–60 giây. Shorts được viết và vẽ riêng.
- Nét vẽ mực tay, nhân vật trắng đen, bối cảnh có màu, tái dùng bộ vẽ trong `hai-ong/lib.py`.
- *(tự chọn)* Giọng đọc Kokoro, chạy trên máy, miễn phí, giấy phép Apache 2.0. ElevenLabs không đủ hạn mức cho nhịp này.
- Phụ đề tiếng Anh. Kịch bản kèm bản dịch tiếng Việt để duyệt.

## Không làm
- Không dùng clip trận đấu, ảnh báo chí hay kịch bản của kênh khác.
- Không dùng một khuôn cho mọi video: mỗi video có góc kể và hình ảnh trung tâm riêng.
- Không đăng khi bạn chưa duyệt đúng bản video đó.
- Không khẳng định điều xấu về người còn sống nếu chỉ có tin đồn.

## Cách làm đã cân nhắc
1. **Vẽ bằng code + giọng Kokoro (đã chọn):** gần như không tốn tiền, hình riêng; đổi lại tốn công vẽ.
2. **Ảnh và video AI:** nhanh hơn, nhưng OpenArt còn 7 credit và dễ giống các kênh AI hàng loạt.
3. **Clip trận đấu + lời bình:** dễ hút xem, nhưng rủi ro bản quyền cao.

## Luồng việc
Chủ đề đã duyệt → nghiên cứu có nguồn → kịch bản → kiểm tra tính nguyên bản và số liệu → giọng, hình, phụ đề → tiêu đề và thumbnail → bạn duyệt → đăng → xem số liệu, chọn chủ đề tiếp.

Mỗi con số trong kịch bản cần 2 nguồn độc lập hoặc 1 tài liệu gốc. Nguồn được ghi trong mô tả video.

## Doanh thu
Affiliate từ video đầu khi bạn có tài khoản (ghi rõ là link quảng cáo), rồi sản phẩm số, tài trợ, và quảng cáo YouTube khi đủ điều kiện.

## Điểm dừng
- Sau 4 video dài: xem nhịp này có giữ được chất lượng không.
- Sau 12 video dài: xem thời lượng xem trung bình, người đăng ký, nguồn người xem để đi tiếp, đổi góc hoặc đổi ngách.
