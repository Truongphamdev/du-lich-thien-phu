/* ==========================================================================
   content.js — Toàn bộ nội dung Thiên Phú Travel nằm ở đây.
   Sửa tuyến, giá, loại xe → sửa file này. Chữ trên trang (hỏi đáp, đánh giá,
   giới thiệu...) cho 3 ngôn ngữ nằm ở scripts/i18n_text.py, sửa xong chạy
   python3 scripts/build.py.
   ========================================================================== */

window.TP_CONTENT = {

  brand: {
    name: "Thiên Phú Travel",
    slogan: "An toàn, uy tín, vui vẻ, chu đáo, tận tình",
    since: 2011,
    hotline: ["0559 497 866", "0964 559 794"],
    hotlineTel: ["+84559497866", "+84964559794"],
    zalo: "0964559794",
    whatsapp: "84964559794",
    email: "phanson25042102@gmail.com",
    /* URL Web App Google Apps Script nhận form (xem scripts/google-apps-script/HUONG-DAN.md). Để trống = chưa bật. */
    /* Đo lường quảng cáo (js/track.js). Để trống = tắt. fbPixel: ID Meta Pixel; gaId: "G-XXXX";
       adsContact / adsLead: mã chuyển đổi Google Ads (bấm liên hệ / gửi form). */
    tracking: {
      fbPixel: "871114372694222",
      gaId: "",                /* Google Analytics, dạng G-XXXXXXX */
      adsContact: "AW-18514642408/9s9bCNPS_ccdEOiLvPxE",       /* Google Ads: chuyển đổi bấm Gọi/Zalo/WhatsApp, dạng AW-123/AbCd */
      adsLead: "AW-18514642408/iBeqCNDS_ccdEOiLvPxE"         /* Google Ads: chuyển đổi gửi form đặt xe, dạng AW-123/EfGh */
    },
    formUrl: "https://script.google.com/macros/s/AKfycby9SL4NyljqehP0W_WzGXMEKzjpS82L5TrOO11p8NcP1fqCOGKHyH2XS6gC_df6aBlw/exec",
    facebook: "https://www.facebook.com/share/19cJy7iHVu/?mibextid=wwXIfr",
    area: ["TP. Hồ Chí Minh", "Mũi Né", "Đà Lạt", "Nha Trang", "Cam Ranh", "Phú Yên", "Quy Nhơn", "Vũng Tàu", "Cần Thơ"]
  },

  /* Loại xe. seats: số chỗ ghi trên thẻ; pax: số khách tối đa (để tự chọn xe theo số khách).
     Tên và số vali theo từng ngôn ngữ nằm ở js/i18n.js (car_4, bags_4...). */
  cars: [
    { id: "4", seats: 4, pax: 4, photo: "img/p/c-4.jpg" },
    { id: "7", seats: 7, pax: 7, photo: "img/p/c-7.jpg" },
    { id: "16", seats: 16, pax: 16, photo: "img/p/c-16.jpg" },
    { id: "9", seats: 9, pax: 9, photo: "img/p/c-9.jpg" }
  ],

  /* 4 tuyến hiện ở mục "Tuyến xe phổ biến" trang chủ, theo thứ tự này. */
  popular: ["cxr-nt", "dl-nt", "hcm-dl", "hcm-mn"],

  /* Tuyến đường & giá trọn xe một chiều (VND), 12/2026 theo bảng giá web mẫu khách chọn.
     price: { 4: xe 4 chỗ, 7: xe 7 chỗ, 16: xe 16 chỗ, 9: Limousine 9 chỗ }; thiếu loại nào là báo giá riêng.
     4 tuyến Phú Yên, Quy Nhơn: giá 16 chỗ và Limousine là giá ước (web mẫu không có), chờ khách chốt.
     km/hours: ước tính. Mọi tuyến chạy hai chiều, cùng giá.  */
  routes: [
    { id: "hcm-mn", from: "TP. Hồ Chí Minh", to: "Mũi Né", km: "190-210 km", hours: "≈ 3,5 giờ", price: { 4: 1400000, 7: 1500000, 16: 2500000, 9: 3000000 }, photo: "img/p/hcm-muine.jpg",
      note: "Cao tốc Dầu Giây – Phan Thiết, đón tận nhà hoặc sân bay Tân Sơn Nhất." },
    { id: "hcm-dl", from: "TP. Hồ Chí Minh", to: "Đà Lạt", km: "300-310 km", hours: "≈ 6,5 giờ", price: { 4: 2400000, 7: 2500000, 16: 4500000, 9: 6000000 }, photo: "img/p/hcm-dalat.jpg",
      note: "Qua đèo Bảo Lộc hoặc cao tốc mới, dừng nghỉ giữa chặng theo ý bạn." },
    { id: "hcm-vt", from: "TP. Hồ Chí Minh", to: "Vũng Tàu", km: "95-110 km", hours: "≈ 2 giờ", price: { 4: 900000, 7: 1000000, 16: 2200000, 9: 2500000 }, photo: "img/p/hcm-vungtau.jpg",
      note: "Cao tốc Biên Hòa – Vũng Tàu, đi sáng tới nơi kịp tắm biển." },
    { id: "hcm-nt", from: "TP. Hồ Chí Minh", to: "Nha Trang", km: "420-440 km", hours: "≈ 7 giờ", price: { 4: 2700000, 7: 2800000, 16: 4500000, 9: 6000000 }, photo: "img/p/hcm-nhatrang.jpg",
      note: "Chạy cao tốc suốt tuyến, khởi hành sớm hoặc chạy đêm theo yêu cầu." },
    { id: "hcm-cxr", from: "TP. Hồ Chí Minh", to: "Sân bay Cam Ranh", km: "390-410 km", hours: "≈ 6,5 giờ", price: { 4: 2700000, 7: 2800000, 16: 4500000, 9: 6000000 }, photo: "img/p/hcm-sbcr.jpg",
      note: "Đưa thẳng ra sân bay Cam Ranh, canh giờ bay cho bạn." },
    { id: "hcm-ct", from: "TP. Hồ Chí Minh", to: "Cần Thơ", km: "160-170 km", hours: "≈ 3,5 giờ", price: { 4: 1400000, 7: 1500000, 16: 2500000, 9: 3000000 }, photo: "img/p/hcm-cantho.jpg",
      note: "Cao tốc Trung Lương – Mỹ Thuận, về miền Tây trong buổi sáng." },
    { id: "cxr-nt", from: "Sân bay Cam Ranh", to: "Nha Trang", km: "35 km", hours: "≈ 45 phút", price: { 4: 400000, 7: 450000, 16: 900000, 9: 1200000 }, photo: "img/p/sbcr-nhatrang.jpg",
      note: "Đón trả tận cổng, canh giờ bay. Máy bay trễ vẫn chờ." },
    { id: "cxr-dl", from: "Sân bay Cam Ranh", to: "Đà Lạt", km: "150-160 km", hours: "≈ 3,5 giờ", price: { 4: 1000000, 7: 1100000, 16: 2100000, 9: 2600000 }, photo: "img/p/sbcr-dalat.jpg",
      note: "Đón ngay cổng ra sân bay, lên thẳng Đà Lạt, không cần vào Nha Trang." },
    { id: "cxr-mn", from: "Sân bay Cam Ranh", to: "Mũi Né", km: "200-220 km", hours: "≈ 3,5 giờ", price: { 4: 1400000, 7: 1500000, 16: 2500000, 9: 3000000 }, photo: "img/p/sbcr-muine.jpg",
      note: "Xuống máy bay đi thẳng Mũi Né theo cao tốc ven biển." },
    { id: "mn-dl", from: "Mũi Né", to: "Đà Lạt", km: "150-170 km", hours: "≈ 4 giờ", price: { 4: 1400000, 7: 1500000, 16: 2500000, 9: 3000000 }, photo: "img/p/muine-dalat.jpg",
      note: "Từ biển lên cao nguyên qua đèo Đại Ninh." },
    { id: "mn-vt", from: "Mũi Né", to: "Vũng Tàu", km: "160-180 km", hours: "≈ 3 giờ", price: { 4: 1400000, 7: 1500000, 16: 2500000, 9: 3000000 }, photo: "img/p/muine-vungtau.jpg",
      note: "Đường biển Hồ Tràm – Long Hải, ghé Bàu Trắng nếu muốn." },
    { id: "mn-cr", from: "Mũi Né", to: "Cam Ranh", km: "190-210 km", hours: "≈ 3,5 giờ", price: { 4: 1400000, 7: 1500000, 16: 2500000, 9: 3000000 }, photo: "img/p/muine-camranh.jpg",
      note: "Cao tốc qua Phan Rang, có thể ghé Vĩnh Hy dọc đường." },
    { id: "dl-cr", from: "Đà Lạt", to: "Cam Ranh", km: "150-160 km", hours: "≈ 3,5 giờ", price: { 4: 1000000, 7: 1100000, 16: 2100000, 9: 2600000 }, photo: "img/p/dalat-camranh.jpg",
      note: "Xuống đèo Khánh Lê, tới Bãi Dài, Bình Ba và các resort Cam Ranh." },
    { id: "dl-nt", from: "Đà Lạt", to: "Nha Trang", km: "140-150 km", hours: "≈ 3,5 giờ", price: { 4: 900000, 7: 1000000, 16: 2000000, 9: 2400000 }, photo: "img/p/dalat-nhatrang.jpg",
      note: "Đường đèo Khánh Lê, tài xế quen tay, chạy hai chiều mỗi ngày." },
    { id: "nt-py", from: "Nha Trang", to: "Phú Yên", km: "100-120 km", hours: "≈ 2,5 giờ", price: { 4: 1000000, 7: 1100000, 16: 2100000, 9: 2600000 }, photo: "img/p/nhatrang-phuyen.jpg",
      note: "Qua đèo Cả, ghé Đại Lãnh, Gành Đá Đĩa, tháp Nhạn Tuy Hòa." },
    { id: "nt-qn", from: "Nha Trang", to: "Quy Nhơn", km: "220-240 km", hours: "≈ 5 giờ", price: { 4: 1600000, 7: 1700000, 16: 2900000, 9: 3600000 }, photo: "img/p/nhatrang-quynhon.jpg",
      note: "Đường ven biển đẹp, ghé Kỳ Co hoặc Eo Gió trên đường." },
    { id: "dl-py", from: "Đà Lạt", to: "Phú Yên", km: "260-280 km", hours: "≈ 6 giờ", price: { 4: 1600000, 7: 1700000, 16: 2900000, 9: 3600000 }, photo: "img/p/dalat-phuyen.jpg",
      note: "Xuống đèo Khánh Lê, men biển ra Phú Yên." },
    { id: "dl-qn", from: "Đà Lạt", to: "Quy Nhơn", km: "370-400 km", hours: "≈ 8 giờ", price: { 4: 2400000, 7: 2500000, 16: 4500000, 9: 6000000 }, photo: "img/p/dalat-quynhon.jpg",
      note: "Tuyến dài, tài xế nghỉ giữa chặng, có thể ghé Nha Trang ăn trưa." }
  ]
};
