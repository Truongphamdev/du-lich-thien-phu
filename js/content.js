/* ==========================================================================
   content.js — Toàn bộ nội dung Thiên Phú Travel nằm ở đây.
   Sửa tuyến, giá, câu hỏi, đánh giá → chỉ cần sửa file này.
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

  /* ẢNH: mỗi mục có `photo` (ảnh JPG do AI tạo, xem img/PROMPTS.md) và `img`
     (SVG tạm). Trang ưu tiên JPG; chưa có file JPG thì tự dùng SVG.           */
  /* Loại xe đang nhận. pax: số khách tối đa theo thông tin chủ xe. */
  cars: [
    { id: "4", name: "Xe 4 chỗ", pax: 4, bags: "2 vali lớn", photo: "img/car-4.jpg", img: "img/car-4.svg",
      note: "Sedan máy lạnh, êm và tiết kiệm cho cặp đôi hoặc nhóm nhỏ." },
    { id: "7", name: "Xe 7 chỗ", pax: 7, bags: "4 vali lớn", photo: "img/car-7.jpg", img: "img/car-7.svg",
      note: "Gầm cao, rộng rãi cho gia đình, nhóm bạn và đoàn mang nhiều hành lý." },
    { id: "16", name: "Xe 16 chỗ", pax: 14, bags: "nhiều hành lý", photo: "img/car-16.jpg", img: "",
      note: "Cho đoàn đông, công ty đi nghỉ hoặc đón tiễn sân bay số lượng lớn. Báo giá theo tuyến." }
  ],

  /* Ảnh thực tế dịch vụ. Thiếu file nào thì thẻ đó tự ẩn. */
  gallery: [
    { photo: "img/gal-fleet.jpg",      caption: "Đội xe 4, 7 và 16 chỗ, đời mới, bảo dưỡng định kỳ" },
    { photo: "img/gal-nhatrang.jpg",   caption: "Khám phá Nha Trang: biển xanh, đảo đẹp, ẩm thực phong phú" },
    { photo: "img/gal-dalat-road.jpg", caption: "Đà Lạt, thành phố ngàn hoa, tuyến quen thuộc 15 năm" },
    { photo: "img/gal-airport.jpg",    caption: "Đón tiễn sân bay Cam Ranh, tài xế hỗ trợ hành lý" },
    { photo: "img/gal-interior.jpg",   caption: "Nước suối, khăn lạnh sẵn trên xe" }
  ],

  /* Tuyến đường & giá trọn xe (VND), cập nhật 12/2026 theo bảng giá chủ xe.
     km/hours: ước tính. Mọi tuyến chạy hai chiều, cùng giá. featured: thẻ to ở mục điểm đến. */
  routes: [
    { id: "hcm-mn", from: "TP. Hồ Chí Minh", to: "Mũi Né", km: "190-210 km", hours: "≈ 3,5 giờ", price: { 4: 1400000, 7: 1500000 }, photo: "img/r-hcm-muine.jpg", img: "img/dest-phanthiet.svg", featured: true,
      note: "Cao tốc Dầu Giây – Phan Thiết, đón tận nhà hoặc sân bay Tân Sơn Nhất." },
    { id: "hcm-dl", from: "TP. Hồ Chí Minh", to: "Đà Lạt", km: "300-310 km", hours: "≈ 6,5 giờ", price: { 4: 2400000, 7: 2500000 }, photo: "img/r-hcm-dalat.jpg", img: "img/dest-dalat.svg", featured: true,
      note: "Qua đèo Bảo Lộc hoặc cao tốc mới, dừng nghỉ giữa chặng theo ý bạn." },
    { id: "hcm-vt", from: "TP. Hồ Chí Minh", to: "Vũng Tàu", km: "95-110 km", hours: "≈ 2 giờ", price: { 4: 900000, 7: 1000000 }, photo: "img/r-hcm-vungtau.jpg", img: "img/dest-vungtau.svg",
      note: "Cao tốc Biên Hòa – Vũng Tàu, đi sáng tới nơi kịp tắm biển." },
    { id: "hcm-nt", from: "TP. Hồ Chí Minh", to: "Nha Trang", km: "420-440 km", hours: "≈ 7 giờ", price: { 4: 2700000, 7: 2800000 }, photo: "img/r-hcm-nhatrang.jpg", img: "img/dest-saigon.svg", featured: true,
      note: "Chạy cao tốc suốt tuyến, khởi hành sớm hoặc chạy đêm theo yêu cầu." },
    { id: "hcm-cxr", from: "TP. Hồ Chí Minh", to: "Sân bay Cam Ranh", km: "390-410 km", hours: "≈ 6,5 giờ", price: { 4: 2700000, 7: 2800000 }, photo: "img/r-hcm-sbcr.jpg", img: "img/dest-camranh.svg",
      note: "Đưa thẳng ra sân bay Cam Ranh, canh giờ bay cho bạn." },
    { id: "hcm-ct", from: "TP. Hồ Chí Minh", to: "Cần Thơ", km: "160-170 km", hours: "≈ 3,5 giờ", price: { 4: 1400000, 7: 1500000 }, photo: "img/r-hcm-cantho.jpg", img: "img/dest-saigon.svg",
      note: "Cao tốc Trung Lương – Mỹ Thuận, về miền Tây trong buổi sáng." },
    { id: "cxr-nt", from: "Sân bay Cam Ranh", to: "Nha Trang", km: "35 km", hours: "≈ 45 phút", price: { 4: 300000, 7: 350000 }, photo: "img/r-sbcr-nhatrang.jpg", img: "img/dest-camranh.svg", featured: true,
      note: "Đón trả tận cổng, canh giờ bay. Máy bay trễ vẫn chờ." },
    { id: "cxr-dl", from: "Sân bay Cam Ranh", to: "Đà Lạt", km: "150-160 km", hours: "≈ 3,5 giờ", price: { 4: 1000000, 7: 1100000 }, photo: "img/r-sbcr-dalat.jpg", img: "img/dest-dalat.svg", featured: true,
      note: "Đón ngay cổng ra sân bay, lên thẳng Đà Lạt, không cần vào Nha Trang." },
    { id: "cxr-mn", from: "Sân bay Cam Ranh", to: "Mũi Né", km: "200-220 km", hours: "≈ 3,5 giờ", price: { 4: 1400000, 7: 1500000 }, photo: "img/r-sbcr-muine.jpg", img: "img/dest-phanthiet.svg",
      note: "Xuống máy bay đi thẳng Mũi Né theo cao tốc ven biển." },
    { id: "mn-dl", from: "Mũi Né", to: "Đà Lạt", km: "150-170 km", hours: "≈ 4 giờ", price: { 4: 1400000, 7: 1500000 }, photo: "img/r-muine-dalat.jpg", img: "img/dest-dalat.svg",
      note: "Từ biển lên cao nguyên qua đèo Đại Ninh." },
    { id: "mn-vt", from: "Mũi Né", to: "Vũng Tàu", km: "160-180 km", hours: "≈ 3 giờ", price: { 4: 1400000, 7: 1500000 }, photo: "img/r-muine-vungtau.jpg", img: "img/dest-vungtau.svg",
      note: "Đường biển Hồ Tràm – Long Hải, ghé Bàu Trắng nếu muốn." },
    { id: "mn-cr", from: "Mũi Né", to: "Cam Ranh", km: "190-210 km", hours: "≈ 3,5 giờ", price: { 4: 1400000, 7: 1500000 }, photo: "img/r-muine-camranh.jpg", img: "img/dest-phanrang.svg",
      note: "Cao tốc qua Phan Rang, có thể ghé Vĩnh Hy dọc đường." },
    { id: "dl-cr", from: "Đà Lạt", to: "Cam Ranh", km: "150-160 km", hours: "≈ 3,5 giờ", price: { 4: 1000000, 7: 1100000 }, photo: "img/r-dalat-camranh.jpg", img: "img/dest-camranh.svg",
      note: "Xuống đèo Khánh Lê, tới Bãi Dài, Bình Ba và các resort Cam Ranh." },
    { id: "dl-nt", from: "Đà Lạt", to: "Nha Trang", km: "140-150 km", hours: "≈ 3,5 giờ", price: { 4: 900000, 7: 1000000 }, photo: "img/r-dalat-nhatrang.jpg", img: "img/dest-dalat.svg", featured: true,
      note: "Đường đèo Khánh Lê, tài xế quen tay, chạy hai chiều mỗi ngày." },
    { id: "nt-py", from: "Nha Trang", to: "Phú Yên", km: "100-120 km", hours: "≈ 2,5 giờ", price: { 4: 1000000, 7: 1100000 }, photo: "img/r-nhatrang-phuyen.jpg", img: "img/dest-tuyhoa.svg",
      note: "Qua đèo Cả, ghé Đại Lãnh, Gành Đá Đĩa, tháp Nhạn Tuy Hòa." },
    { id: "nt-qn", from: "Nha Trang", to: "Quy Nhơn", km: "220-240 km", hours: "≈ 5 giờ", price: { 4: 1600000, 7: 1700000 }, photo: "img/r-nhatrang-quynhon.jpg", img: "img/dest-quynhon.svg",
      note: "Đường ven biển đẹp, ghé Kỳ Co hoặc Eo Gió trên đường." },
    { id: "dl-py", from: "Đà Lạt", to: "Phú Yên", km: "260-280 km", hours: "≈ 6 giờ", price: { 4: 1600000, 7: 1700000 }, photo: "img/r-dalat-phuyen.jpg", img: "img/dest-tuyhoa.svg",
      note: "Xuống đèo Khánh Lê, men biển ra Phú Yên." },
    { id: "dl-qn", from: "Đà Lạt", to: "Quy Nhơn", km: "370-400 km", hours: "≈ 8 giờ", price: { 4: 2400000, 7: 2500000 }, photo: "img/r-dalat-quynhon.jpg", img: "img/dest-quynhon.svg",
      note: "Tuyến dài, tài xế nghỉ giữa chặng, có thể ghé Nha Trang ăn trưa." }
  ],

  /* Năm giá trị trong slogan của Thiên Phú, mỗi giá trị kèm một cam kết cụ thể. */
  values: [
    { title: "An toàn",   text: "Xe đăng kiểm, bảo hiểm hành khách đầy đủ. Tài xế không chạy ẩu, không nghe máy khi đang lái." },
    { title: "Uy tín",    text: "Chạy tuyến từ 2011. Giá chốt trước khi lên xe, không phát sinh dọc đường." },
    { title: "Vui vẻ",    text: "Tài xế thân thiện, biết chỗ ăn ngon và điểm dừng đẹp để gợi ý cho bạn." },
    { title: "Chu đáo",   text: "Có nước suối, khăn lạnh trên xe. Nhắc giờ, gọi trước khi tới đón." },
    { title: "Tận tình",  text: "Hỗ trợ hành lý, chờ khi bạn muốn dừng chụp hình hay ghé mua đặc sản." }
  ],

  /* Trang giới thiệu: vì sao khách chọn Thiên Phú. */
  why: [
    { title: "Xe đời mới, sạch sẽ", text: "Bảo dưỡng định kỳ, đăng kiểm và bảo hiểm hành khách đầy đủ. Lên xe là máy lạnh đã mát." },
    { title: "Tài xế quen đường", text: "Chạy đèo Khánh Lê, đèo Cả và đường ven biển từ 2011. Biết chỗ dừng đẹp, quán ăn ngon để gợi ý." },
    { title: "Đúng giờ, hỗ trợ 24/7", text: "Gọi trước 15 phút khi sắp tới đón. Máy bay trễ vẫn chờ, nửa đêm gọi vẫn có người nghe." },
    { title: "Giá minh bạch", text: "Giá niêm yết trên web, chốt trước khi lên xe. Không phát sinh dọc đường, không phí ẩn." },
    { title: "Linh hoạt theo lịch của bạn", text: "Muốn đi sớm, chạy đêm, ghé thêm điểm hay dừng chụp hình đều sắp xếp được." },
    { title: "Chu đáo từng chuyến", text: "Nước suối, khăn lạnh sẵn trên xe. Hỗ trợ hành lý, trẻ nhỏ và người lớn tuổi." }
  ],

  /* Trang liên hệ: các dịch vụ chính đang nhận. */
  services: [
    { title: "Đưa đón sân bay Cam Ranh", text: "Đón tận cổng đến, trả tận khách sạn. Theo dõi giờ bay, trễ không tính thêm phí chờ." },
    { title: "Đà Lạt, Nha Trang và các tỉnh", text: "Phú Yên, Quy Nhơn, Cam Ranh, Mũi Né, TP. Hồ Chí Minh. Một chiều hoặc khứ hồi." },
    { title: "Tour Nha Trang trong ngày", text: "Xe riêng đi Vĩnh Hy, Bãi Dài, Dốc Lết, Ba Hồ hoặc tự chọn điểm, tài xế chờ cả ngày." },
    { title: "Xe nhiều ngày, ở lại phục vụ", text: "Đi 2 đến 5 ngày quanh Đà Lạt, Phan Thiết hay dọc biển, xe và tài xế theo suốt chuyến." },
    { title: "Đưa đón đoàn công ty", text: "Xe 7 và 16 chỗ cho đoàn nghỉ mát, hội nghị, team building. Xuất hóa đơn đầy đủ." },
    { title: "Xe một chiều liên tỉnh", text: "Chỉ cần đi một chiều, trả giá một chiều. Không ghép khách, không chờ gom chuyến." }
  ],

  /* Đánh giá mẫu. Thay bằng lời khách thật trước khi chạy quảng cáo. */
  quotes: [
    { name: "Chị Minh Thư", where: "Nha Trang đi Đà Lạt", initial: "T",
      text: "Đặt tối hôm trước, sáng sớm anh tài đã đứng trước khách sạn. Đèo Khánh Lê sương mù mà xe chạy rất chắc, hai bé ngủ một mạch tới Đà Lạt." },
    { name: "Anh Hoàng Nam", where: "Đón sân bay Cam Ranh", initial: "N",
      text: "Máy bay trễ hơn một tiếng, tài xế vẫn canh và nhắn tin trước. Ra cổng là có xe, giá đúng như đã báo qua Zalo." },
    { name: "Nhóm bạn của Lan", where: "Nha Trang đi Quy Nhơn", initial: "L",
      text: "Sáu người lấy xe 7 chỗ, dọc đường muốn ghé Eo Gió chụp hình, anh tài chờ thoải mái không hối. Tính ra rẻ hơn đi từng chặng." }
  ],

  faq: [
    { q: "Đặt xe trước bao lâu?",
      a: "Trước một ngày là chắc chắn có xe. Đặt trong ngày vẫn xếp được nếu xe rảnh, bạn cứ gọi hotline để kiểm tra ngay." },
    { q: "Giá đã gồm những gì?",
      a: "Giá trọn xe đã gồm xăng, phí cầu đường và tài xế cho một chiều. Không gồm phí gửi xe ở điểm bạn yêu cầu dừng. Khứ hồi hoặc đi nhiều điểm sẽ báo giá riêng, thường rẻ hơn cộng từng chặng." },
    { q: "Có ghép khách không?",
      a: "Không. Xe bạn đặt là xe riêng, chạy giờ bạn chọn, không chờ gom khách." },
    { q: "Đón sân bay, máy bay trễ thì sao?",
      a: "Bạn gửi số chuyến bay khi đặt. Tài xế theo dõi giờ hạ cánh và chờ tại cổng, không tính thêm phí chờ." },
    { q: "Đổi hoặc hủy chuyến thế nào?",
      a: "Báo trước 12 giờ so với giờ khởi hành là không mất phí. Chỉ cần nhắn Zalo hoặc gọi." },
    { q: "Có xuất hóa đơn không?",
      a: "Có, cho khách công tác hoặc công ty. Nhắn trước khi đi để bên mình chuẩn bị." }
  ]
};
