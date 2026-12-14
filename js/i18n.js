/* ==========================================================================
   i18n.js — Chữ cho phần do JS vẽ (thẻ tuyến, thẻ xe, form đặt xe, tin nhắn).
   Ngôn ngữ lấy từ <html lang>, do scripts/build.py ghi sẵn cho từng trang.
   Mỗi khóa: [tiếng Việt, tiếng Anh, tiếng Nga]. Chuỗi có {n}, {x} sẽ được thay.
   ========================================================================== */
(function () {
  "use strict";
  var LANGS = ["vi", "en", "ru"];
  var lang = String(document.documentElement.lang || "vi").slice(0, 2);
  if (LANGS.indexOf(lang) < 0) { lang = "vi"; }
  var idx = LANGS.indexOf(lang);

  var UI = {
    car_4: ["Xe 4 chỗ", "Sedan", "Седан"],
    car_7: ["Xe 7 chỗ", "SUV", "Внедорожник"],
    car_16: ["Xe 16 chỗ", "Minibus", "Микроавтобус"],
    car_9: ["Limousine 9 chỗ", "Limousine", "Лимузин"],
    seats: ["{n} chỗ", "{n} seats", "{n} мест"],
    seats_4: ["4 chỗ", "4 seats", "4 места"],
    bags_4: ["2–3 vali", "2–3 luggage", "2–3 чемодана"],
    bags_7: ["4–5 vali", "4–5 luggage", "4–5 чемоданов"],
    bags_16: ["10–15 vali", "10–15 luggage", "10–15 чемоданов"],
    bags_9: ["6–8 vali", "6–8 luggage", "6–8 чемоданов"],
    too_small: ["Không đủ chỗ cho {n} khách", "Not enough seats for {n} passengers", "Мало мест для {n} пассажиров"],
    from: ["Từ", "From", "от"],
    on_request: ["Báo giá riêng", "On request", "По запросу"],
    ask_quote: ["Liên hệ báo giá", "Ask for a quote", "Цена по запросу"],
    view_prices: ["Xem giá", "View prices", "Смотреть цены"],
    book: ["Đặt xe", "Book", "Заказать"],
    select_car: ["Chọn xe", "Select vehicle", "Выбрать"],
    other_place: ["Nơi khác", "Other location", "Другое место"],
    trip_1c: ["một chiều", "one way", "в одну сторону"],
    trip_kh: ["khứ hồi", "round trip", "туда и обратно"],
    note_noroute: ["Tuyến này chưa có giá niêm yết, Thiên Phú báo giá khi gọi lại.",
                   "No fixed price for this route yet. We will send you a quote.",
                   "Для этого маршрута нет фиксированной цены. Мы пришлём предложение."],
    note_kh: ["Khứ hồi = giá một chiều × 2.", "Round trip · one-way price × 2.", "Туда и обратно · цена в одну сторону × 2."],
    note_ok: ["Giá trọn xe, đã gồm xăng, cầu đường và tài xế.",
              "Price per vehicle. Fuel, tolls and driver included.",
              "Цена за автомобиль. Топливо, платные дороги и водитель включены."],
    err_same: ["Điểm trả đang trùng điểm đón.", "Drop-off is the same as pickup.", "Пункт назначения совпадает с пунктом отправления."],
    err_date: ["Chọn ngày đón để bên mình xếp xe.", "Please choose a pickup date.", "Выберите дату поездки."],
    err_name: ["Cho Thiên Phú biết tên để tiện xưng hô.", "Please enter your name.", "Укажите ваше имя."],
    err_phone: ["Số điện thoại chưa đúng, ví dụ 0912 345 678.",
                "Please enter a valid phone number with country code, e.g. +44 7700 900123.",
                "Укажите номер с кодом страны, например +7 912 345-67-89."],
    ok_sent: ["Đã gửi yêu cầu. Thiên Phú sẽ gọi hoặc nhắn lại cho bạn trong ít phút.",
              "Request sent. We will call or message you within a few minutes.",
              "Заявка отправлена. Мы позвоним или напишем вам в течение нескольких минут."],
    ok_fail: ["Chưa gửi được. Bạn thử lại hoặc gọi {x} giúp mình.",
              "Could not send. Please try again or message us on WhatsApp {x}.",
              "Не удалось отправить. Попробуйте ещё раз или напишите в WhatsApp {x}."],
    ok_wa: ["Đã mở WhatsApp với tin nhắn soạn sẵn. Bấm gửi là xong.",
            "WhatsApp is open with your message ready. Just tap send.",
            "WhatsApp открыт с готовым сообщением. Просто нажмите «Отправить»."],
    ok_zalo_copy: ["Đã sao chép nội dung đặt xe. Dán vào khung chat Zalo vừa mở rồi gửi.",
                   "Booking details copied. Paste them into the Zalo chat that just opened and send.",
                   "Данные заказа скопированы. Вставьте их в открывшийся чат Zalo и отправьте."],
    ok_zalo_open: ["Đã mở Zalo. Nhắn giúp: {x}", "Zalo is open. Please send: {x}", "Zalo открыт. Отправьте: {x}"],
    pax_n: ["{n} khách", "{n} passengers", "пассажиров: {n}"],
    pax_1: ["1 khách", "1 passenger", "1 пассажир"],
    bags_1: ["1 vali", "1 suitcase", "1 чемодан"],
    bags_none: ["không có", "none", "без багажа"],
    bags_n: ["{n} vali", "{n} suitcases", "чемоданов: {n}"],
    msg_hello: ["Chào Thiên Phú Travel, mình muốn đặt", "Hello Thien Phu Travel, I would like to book a car:", "Здравствуйте, Thien Phu Travel! Хочу заказать автомобиль:"],
    msg_from: ["từ", "from", "из"],
    msg_to: ["đi", "to", "в"],
    msg_on: ["ngày", "on", "на"],
    msg_at: ["lúc", "at", "в"],
    msg_bags: ["hành lý", "luggage", "багаж"],
    msg_price: ["Giá trên web", "Website price", "Цена на сайте"],
    msg_name: ["Tên", "Name", "Имя"],
    msg_phone: ["SĐT", "Phone", "Телефон"],
    msg_note: ["Ghi chú", "Notes", "Комментарий"],
    msg_pick: ["Đón tại", "Pickup", "Адрес подачи"],
    msg_drop: ["Trả tại", "Drop-off", "Адрес высадки"],
    msg_flight: ["Chuyến bay", "Flight", "Рейс"],
    msg_return: ["Chiều về", "Return", "Обратно"],
    msg_contact: ["Liên hệ qua", "Contact via", "Связь через"],
    via_whatsapp: ["WhatsApp", "WhatsApp", "WhatsApp"],
    via_zalo: ["Zalo", "Zalo", "Zalo"],
    via_phone: ["Gọi điện", "Phone call", "Звонок"],
    via_email: ["Email", "Email", "E-mail"],
    prices_for: ["Giá cho tuyến", "Prices for", "Цены на маршрут"],
    lab_oneway: ["Một chiều", "One way", "В одну сторону"],
    lab_round: ["Khứ hồi", "Round trip", "Туда и обратно"],
    usd: ["(~ {n} USD)", "(~ {n} USD)", "(~ {n} USD)"],
    seats_n: ["{n} chỗ", "{n} seats", "{n} мест"],
    ph_pick: ["Khách sạn, địa chỉ hoặc sân bay ở {x}", "Hotel, address or airport in {x}", "Отель, адрес или аэропорт: {x}"],
    ph_drop: ["Khách sạn hoặc địa chỉ ở {x}", "Hotel or address in {x}", "Отель или адрес: {x}"],
    err_pick: ["Nhập điểm đón cụ thể (khách sạn, địa chỉ, sân bay).", "Please enter the exact pickup location.", "Укажите точный адрес подачи."],
    err_drop: ["Nhập điểm trả cụ thể.", "Please enter the exact drop-off location.", "Укажите точный адрес высадки."],
    err_time: ["Chọn giờ đón.", "Please choose a pickup time.", "Выберите время подачи."],
    err_rdate: ["Ngày về phải sau ngày đi.", "Return date must be after the pickup date.", "Дата возвращения должна быть позже даты поездки."],
    err_email: ["Email chưa đúng, ví dụ ten@gmail.com.", "Please enter a valid email address.", "Укажите корректный e-mail."],
    ok_phone: ["Thiên Phú sẽ gọi cho bạn theo số {x} trong ít phút để xác nhận.", "We will call you at {x} within a few minutes to confirm.", "Мы позвоним вам по номеру {x} в течение нескольких минут."],
    ok_email: ["Thiên Phú sẽ gửi xác nhận tới {x} và gọi lại nếu cần.", "We will send the confirmation to {x} shortly.", "Мы отправим подтверждение на {x} в ближайшее время."]
  };

  /* Tên địa điểm 3 thứ tiếng nằm ở content.js (places), dùng chung với scripts/build.py. */
  var PLACES = (window.TP_CONTENT && window.TP_CONTENT.places) || {};
  var USD_RATE = (window.TP_CONTENT && window.TP_CONTENT.brand.usdRate) || 0;

  /** Chữ của khóa `key` ở ngôn ngữ trang; `vars` thay {n}, {x}. `forceVi` lấy bản tiếng Việt. */
  function t(key, vars, forceVi) {
    var row = UI[key]; if (!row) { return key; }
    var s = row[forceVi ? 0 : idx] || row[0];
    if (vars) { Object.keys(vars).forEach(function (k) { s = s.split("{" + k + "}").join(vars[k]); }); }
    return s;
  }

  /** Tên địa điểm theo ngôn ngữ. `short`: tên ngắn (TP.HCM) cho thẻ và bảng tiếng Việt. */
  function place(p, short, forceVi) {
    if (p === "Nơi khác") { return t("other_place", null, forceVi); }
    var row = PLACES[p]; if (!row) { return p; }
    if (forceVi || lang === "vi") { return short ? row[1] : row[0]; }
    return lang === "en" ? row[2] : row[3];
  }

  /** Tiền: 1.400.000đ (vi), 1,400,000 VND (en), 1 400 000 ₫ (ru). */
  function money(n, forceVi) {
    var lg = forceVi ? "vi" : lang;
    if (lg === "en") { return n.toLocaleString("en-US") + " VND"; }
    if (lg === "ru") { return n.toLocaleString("ru-RU").replace(/\s/g, " ") + " ₫"; }
    return n.toLocaleString("vi-VN") + "đ";
  }

  /** Thời gian chạy: "≈ 3,5 giờ" → "≈ 3.5 h" / "≈ 3,5 ч"; "≈ 45 phút" → "≈ 45 min". */
  function duration(s) {
    if (lang === "vi") { return s; }
    var out = s.replace("giờ", lang === "en" ? "h" : "ч").replace("phút", lang === "en" ? "min" : "мин");
    return lang === "en" ? out.replace(/(\d),(\d)/, "$1.$2") : out;
  }

  /** Quãng đường: "190-210 km" → "190–210 км" (ru). */
  function km(s) {
    var out = s.replace("-", "–");
    return lang === "ru" ? out.replace("km", "км") : out;
  }

  /** Đường dẫn trong cùng ngôn ngữ: path("/dat-xe") → "/en/dat-xe". */
  function path(p) {
    var prefix = lang === "vi" ? "" : "/" + lang;
    return p === "/" ? (prefix || "/") : prefix + p;
  }

  /** Giá đô tham khảo cho khách nước ngoài: "(~ 54 USD)"; trang tiếng Việt không hiện. */
  function usd(n) {
    if (lang === "vi" || !USD_RATE || !n) { return ""; }
    return t("usd", { n: Math.round(n / USD_RATE) });
  }

  window.TP_I18N = { lang: lang, t: t, place: place, money: money, usd: usd, duration: duration, km: km, path: path };
})();
