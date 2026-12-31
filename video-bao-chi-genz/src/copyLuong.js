// Tin thật. Nguồn: Nghị định 399/2026/NĐ-CP (ký 2/11/2026, hiệu lực 1/1/2027), thay Nghị định 293/2025/NĐ-CP.
// https://xaydungchinhsach.chinhphu.vn/nghi-dinh-so-399-2026-nd-cp-quy-dinh-muc-luong-toi-thieu-tu-01-01-2027-11926110315241276.htm
// Ca đêm (22h-6h) trả thêm ít nhất 30%: Bộ luật Lao động 2019, Điều 98 và 106.
// Trả thiếu phải trả đủ cộng tiền lãi: Nghị định 283/2026/NĐ-CP (hiệu lực 10/9/2026), theo báo chí. Mức phạt các báo ghi khác nhau nên không đưa vào video.
// Tin tuyển dụng "18K/giờ" là tình huống hư cấu.
export const copyLuong = {
  hook: 2,
  label: 'Kênh kể chuyện, không phải báo. Tin tuyển dụng là ví dụ',
  headline: ['LÀM THÊM', '18K/GIỜ', 'ỔN KHÔNG?'],
  sizes: [160, 222, 140], tops: [284, 520, 818],
  wrong: 'Khoan!', different: 'Coi luật nè!', tagSize: 118,
  // null = không bắn tin đó ra, cho đỡ rối
  say: ['tuyển gấp!', 'việc nhẹ!', '18K một giờ nha', 'dễ lắm!', 'mai làm liền!', null, 'nhận việc đi!', 'thiếu người!', null, null, null, null, null, 'chốt nha?'],
  spot: {4: [300, 1480], 6: [400, 1640], 7: [250, 1790]},   // dời mấy tin nhắn ra khỏi mặt con mèo
  zones: [['I', 27400], ['II', 24400], ['III', 21400], ['IV', 19400]], before: 25500,
};
