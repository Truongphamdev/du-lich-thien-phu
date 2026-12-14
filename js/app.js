/* ==========================================================================
   app.js — Thiên Phú Travel. Vẽ các khối lấy dữ liệu từ content.js (thẻ tuyến,
   thẻ xe, bảng giá), xử lý form đặt xe 2 bước, menu, chọn ngôn ngữ, lọc ảnh.
   Chữ theo ngôn ngữ lấy từ i18n.js (window.TP_I18N).
   ========================================================================== */
(function () {
  "use strict";
  var C = window.TP_CONTENT;
  var I = window.TP_I18N;
  if (!C || !I) { return; }
  var t = I.t;

  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  var OTHER_PLACE = "Nơi khác";
  var TRIPS = { "1c": "trip_1c", "kh": "trip_kh" };
  var ICON_CLOCK = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20Zm1 10.4 3.5 2.1-1 1.7L11 13.5V6h2v6.4Z" fill="currentColor"/></svg>';
  var ICON_TAG = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 12 12 3h8v8l-9 9-8-8Zm13-5a1.5 1.5 0 1 0 0 3 1.5 1.5 0 0 0 0-3Z" fill="currentColor"/></svg>';
  var ICON_USERS = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8Zm0 2c-3.3 0-7 1.7-7 4.5V20h14v-2.5C16 14.7 12.3 13 9 13Zm7.5-2a3 3 0 1 0 0-6 3 3 0 0 0 0 6Zm0 2c-.6 0-1.2.1-1.8.2 1.4 1 2.3 2.4 2.3 4.3V20h5v-2.5c0-2.6-2.9-4.5-5.5-4.5Z" fill="currentColor"/></svg>';
  var ICON_BAG = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 2h6a1 1 0 0 1 1 1v3h3a2 2 0 0 1 2 2v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h3V3a1 1 0 0 1 1-1Zm1 2v2h4V4h-4Z" fill="currentColor"/></svg>';
  var ICON_ARROW = '<svg class="ic ic--sm" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14m-5-5 5 5-5 5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>';

  /** Thoát ký tự HTML trước khi chèn chuỗi vào innerHTML. */
  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  /** Tham số trên URL, ví dụ /dat-xe?tuyen=dl-nt&xe=7 */
  function urlParam(name) {
    try { return new URLSearchParams(window.location.search).get(name) || ""; } catch (e) { return ""; }
  }

  function findRoute(id) { return C.routes.filter(function (r) { return r.id === id; })[0] || null; }
  function findCar(id) { return C.cars.filter(function (c) { return c.id === id; })[0] || C.cars[0]; }

  /** Tên loại xe theo ngôn ngữ; `forceVi` để ghép tin nhắn tiếng Việt cho chủ xe. */
  function carName(id, forceVi) { return t("car_" + id, null, forceVi); }

  /** Danh sách địa điểm cho ô Điểm đón / Điểm trả, theo thứ tự xuất hiện trong bảng tuyến. */
  function places() {
    var seen = {}, out = [];
    C.routes.forEach(function (r) {
      [r.from, r.to].forEach(function (p) { if (!seen[p]) { seen[p] = true; out.push(p); } });
    });
    return out.concat([OTHER_PLACE]);
  }

  /** Tuyến có giá niêm yết giữa hai điểm, chiều nào cũng được; không có thì null. */
  function matchRoute(from, to) {
    return C.routes.filter(function (r) {
      return (r.from === from && r.to === to) || (r.from === to && r.to === from);
    })[0] || null;
  }

  /** Giá niêm yết của chuyến; khứ hồi = giá một chiều × 2 (như web mẫu). Không có giá thì 0. */
  function listedPrice(d) {
    var r = matchRoute(d.from, d.to);
    var one = r && r.price[d.car] ? r.price[d.car] : 0;
    return d.trip === "kh" ? one * 2 : one;
  }

  /** Giá thấp nhất của một loại xe trên mọi tuyến; xe không có giá niêm yết thì 0. */
  function cheapest(carId) {
    return C.routes.reduce(function (m, r) {
      var p = r.price[carId]; return p && (!m || p < m) ? p : m;
    }, 0);
  }

  /* ---------------------------------------------------------------- thẻ tuyến */
  function routeCard(r) {
    return '<article class="route">' +
      '<img src="/' + esc(r.photo) + '" alt="" width="800" height="600" loading="lazy">' +
      '<div class="route__body"><h3><span>' + esc(I.place(r.from, true)) + '</span><small>' + esc(I.place(r.to, true)) + '</small></h3>' +
      '<p class="route__meta">' + ICON_CLOCK + esc(I.duration(r.hours)) + ' · ' + esc(I.km(r.km)) + '</p>' +
      '<p class="route__meta">' + ICON_TAG + t("from") + ' <b>' + I.money(r.price[4]) + '</b></p>' +
      '<button type="button" class="btn btn--sun btn--sm" data-route="' + esc(r.id) + '">' + t("view_prices") + ICON_ARROW + '</button>' +
      '</div></article>';
  }

  function renderRoutes() {
    $$(".routes").forEach(function (host) {
      var list = host.getAttribute("data-mode") === "featured"
        ? (C.popular || []).map(findRoute).filter(Boolean)
        : C.routes;
      host.innerHTML = list.map(routeCard).join("");
    });
  }

  /* ---------------------------------------------------------------- thẻ xe */
  function renderCars() {
    var host = $("#carGrid"); if (!host) { return; }
    host.innerHTML = C.cars.map(function (c) {
      var low = cheapest(c.id);
      var seats = c.seats === 4 ? t("seats_4") : t("seats", { n: c.seats });
      var price = low
        ? '<p class="car__from">' + t("from") + '</p><p class="car__price">' + I.money(low) + "</p>"
        : '<p class="car__from">&nbsp;</p><p class="car__price">' + t("ask_quote") + "</p>";
      return '<article class="car"><div class="car__top"><span class="car__badge">' + esc(carName(c.id)) + '</span>' +
        '<span class="car__seats">' + ICON_USERS + esc(seats) + "</span></div>" +
        '<img src="/' + esc(c.photo) + '" alt="' + esc(carName(c.id)) + '" width="800" height="480" loading="lazy">' +
        '<p class="car__bags">' + ICON_BAG + esc(t("bags_" + c.id)) + "</p>" + price +
        '<button type="button" class="btn btn--sun" data-car="' + esc(c.id) + '">' + t("select_car") + ICON_ARROW + "</button></article>";
    }).join("");
  }

  /* ---------------------------------------------------------------- bảng giá */
  function renderPrices() {
    var body = $("#priceBody"); if (!body) { return; }
    body.innerHTML = C.routes.map(function (r) {
      return "<tr><td><b>" + esc(I.place(r.from, true)) + " ⇄ " + esc(I.place(r.to, true)) + "</b></td>" +
        "<td>" + esc(I.km(r.km)) + " · " + esc(I.duration(r.hours)) + "</td>" +
        '<td class="num" data-label="' + esc(carName("4")) + '">' + I.money(r.price[4]) + "</td>" +
        C.cars.slice(1).map(function (c) {
          return '<td class="num" data-label="' + esc(carName(c.id)) + '">' + (r.price[c.id] ? I.money(r.price[c.id]) : '<small>' + t("on_request") + "</small>") + "</td>";
        }).join("") +
        '<td><button type="button" class="btn btn--sun btn--sm" data-route="' + esc(r.id) + '">' + t("book") + "</button></td></tr>";
    }).join("");
  }

  /* ---------------------------------------------------------------- form đặt xe */
  function fillPlaces() {
    var bFrom = $("#bFrom"), bTo = $("#bTo"); if (!bFrom || !bTo) { return; }
    var opts = places().map(function (p) {
      return '<option value="' + esc(p) + '">' + esc(I.place(p)) + "</option>";
    }).join("");
    bFrom.innerHTML = opts; bTo.innerHTML = opts;
    var first = findRoute((C.popular || [])[0]) || C.routes[0];
    bFrom.value = first.from; bTo.value = first.to;
  }

  /** Loại xe hợp với số khách: tới 4 khách xe 4 chỗ, tới 7 khách xe 7 chỗ, đông hơn xe 16 chỗ. */
  function carForPax(pax) {
    var n = parseInt(pax, 10) || 1;
    return n <= 4 ? "4" : n <= 7 ? "7" : "16";
  }

  function formData(form) {
    var fd = new FormData(form);
    var get = function (k) { return String(fd.get(k) || "").trim(); };
    return {
      from: get("from"), to: get("to"), trip: TRIPS[get("trip")] ? get("trip") : "1c",
      date: get("date"), time: get("time"), pax: get("pax"), bags: get("bags"),
      car: get("car") || carForPax(get("pax")), name: get("name"), phone: get("phone"), note: get("note")
    };
  }

  /** Vẽ lựa chọn xe kèm giá của chuyến đang chọn, giữ lựa chọn hiện tại. */
  function renderCarChoices() {
    var host = $("#bCars"), form = $("#bookForm"); if (!host || !form) { return; }
    var d = formData(form);
    var r = matchRoute(d.from, d.to);
    var pax = parseInt(d.pax, 10) || 1;
    if (findCar(d.car).pax < pax) { d.car = carForPax(pax); }
    host.innerHTML = C.cars.map(function (c) {
      var fits = c.pax >= pax;
      var one = r && r.price[c.id];
      var price = !fits ? t("too_small", { n: pax }) : one ? I.money(d.trip === "kh" ? one * 2 : one) : t("on_request");
      return '<label class="qcar' + (fits ? "" : " is-off") + '"><input type="radio" name="car" value="' + esc(c.id) + '"' + (c.id === d.car ? " checked" : "") + (fits ? "" : " disabled") + ">" +
        '<span class="qcar__box"><img src="/' + esc(c.photo) + '" alt="" width="84" height="56">' +
        '<span class="qcar__name">' + esc(carName(c.id)) + "<small>" + esc(t("max_pax", { n: c.pax })) + ", " + esc(t("bags_" + c.id)) + "</small></span>" +
        '<b class="qcar__price">' + price + "</b></span></label>";
    }).join("");
    var note = $("#bNoteTrip");
    if (note) { note.textContent = !r ? t("note_noroute") : d.trip === "kh" ? t("note_kh") : t("note_ok"); }
  }

  /** Chọn loại xe; xe không đủ chỗ cho số khách đang chọn thì hạ số khách về sức chứa của xe. */
  function setCar(id) {
    var pax = $("#bPax"), car = findCar(id);
    if (pax && (parseInt(pax.value, 10) || 1) > car.pax) { pax.value = String(car.pax); }
    renderCarChoices();
    var radio = $('#bCars input[value="' + id + '"]');
    if (radio) { radio.checked = true; }
  }

  function setErr(form, name, msg) {
    var p = $('[data-err="' + name + '"]', form), input = $('[name="' + name + '"]', form);
    if (p) { p.textContent = msg || ""; }
    if (input) { if (msg) { input.setAttribute("aria-invalid", "true"); } else { input.removeAttribute("aria-invalid"); } }
  }

  function focusFirstError(form) { var bad = $('[aria-invalid="true"]', form); if (bad) { bad.focus(); } }

  /** Bước 1 hợp lệ (tuyến khác nhau, đã chọn ngày) thì mở bước 2. */
  function showStep2(form, quiet) {
    var step = $("#bStep2"); if (!step) { return; }
    var d = formData(form);
    var routeOk = d.from !== d.to || d.from === OTHER_PLACE;
    setErr(form, "to", routeOk ? "" : t("err_same"));
    setErr(form, "date", d.date ? "" : t("err_date"));
    if (!routeOk || !d.date) { if (!quiet) { focusFirstError(form); } return; }
    var wasHidden = step.hidden;
    renderCarChoices();
    step.hidden = false;
    if (wasHidden) {
      step.scrollIntoView({ behavior: "smooth", block: "start" });
      window.setTimeout(function () { var n = $("#bName"); if (n) { n.focus({ preventScroll: true }); } }, 500);
    }
  }

  /** Chọn sẵn tuyến trong form rồi cuộn tới form; chưa chọn ngày thì đưa con trỏ vào ô ngày. */
  function pickRoute(id, carId) {
    var r = findRoute(id), form = $("#bookForm");
    if (!r) { return; }
    if (!form) { window.location.href = I.path("/dat-xe") + "?tuyen=" + encodeURIComponent(id) + (carId ? "&xe=" + carId : ""); return; }
    $("#bFrom").value = r.from; $("#bTo").value = r.to;
    if (carId) { setCar(carId); }
    renderCarChoices();
    $("#dat-xe").scrollIntoView({ behavior: "smooth", block: "start" });
    var date = $("#bDate");
    if (date && !date.value) { window.setTimeout(function () { date.focus({ preventScroll: true }); }, 600); }
    else { showStep2(form, true); }
  }

  function pickCar(id) {
    var form = $("#bookForm");
    if (!form) { window.location.href = I.path("/dat-xe") + "?xe=" + id; return; }
    setCar(id);
    $("#dat-xe").scrollIntoView({ behavior: "smooth", block: "start" });
  }

  function paxText(p, forceVi) { return t("pax_n", { n: p }, forceVi); }
  function bagsText(b, forceVi) { return b === "0" ? t("bags_none", null, forceVi) : t("bags_n", { n: b }, forceVi); }

  /** Tin nhắn đặt xe. `forceVi`: bản tiếng Việt để chủ xe đọc. */
  function compose(d, forceVi) {
    var tt = function (k, v) { return t(k, v, forceVi); };
    var price = listedPrice(d);
    var date = d.date ? d.date.split("-").reverse().join("/") : "";
    return tt("msg_hello") + " " + carName(d.car, forceVi) + " " + tt("msg_from") + " " + I.place(d.from, false, forceVi) + " " +
      tt("msg_to") + " " + I.place(d.to, false, forceVi) + " (" + tt(TRIPS[d.trip]) + "), " + tt("msg_on") + " " + date +
      (d.time ? " " + tt("msg_at") + " " + d.time : "") + ", " + paxText(d.pax, forceVi) + ", " + tt("msg_bags") + ": " + bagsText(d.bags, forceVi) + ". " +
      tt("msg_price") + ": " + (price ? I.money(price, forceVi) : tt("on_request")) + ". " +
      tt("msg_name") + ": " + d.name + ", " + tt("msg_phone") + ": " + d.phone + "." + (d.note ? " " + tt("msg_note") + ": " + d.note : "");
  }

  /** Tin gửi đi: tiếng Việt giữ nguyên; tiếng Anh/Nga kèm bản tiếng Việt cho chủ xe. */
  function message(d) {
    return I.lang === "vi" ? compose(d, true) : compose(d, false) + "\n\n[VI] " + compose(d, true);
  }

  function validate(form, d) {
    var nameOk = d.name.length >= 2;
    var digits = d.phone.replace(/\D/g, "");
    var phoneOk = /^(\+84|0)(\d[\s.]?){8,10}$/.test(d.phone) || (/^\+?[\d\s().-]+$/.test(d.phone) && digits.length >= 8 && digits.length <= 15);
    setErr(form, "name", nameOk ? "" : t("err_name"));
    setErr(form, "phone", phoneOk ? "" : t("err_phone"));
    return nameOk && phoneOk;
  }

  function showOk(text) { var el = $("#bookOk"); if (el) { el.textContent = text; el.hidden = false; } }

  function copyText(s) {
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(s).then(function () { return true; }, function () { return false; });
    }
    return Promise.resolve(false);
  }

  /** Gửi bản sao yêu cầu (tiếng Việt) về Sheet/email của Thiên Phú. */
  function sendToInbox(d, via) {
    if (!window.TP_MAIL) { return Promise.resolve(false); }
    var price = listedPrice(d);
    return window.TP_MAIL.send({
      name: d.name, phone: d.phone, route: I.place(d.from, false, true) + " đi " + I.place(d.to, false, true),
      car: carName(d.car, true), trip: t(TRIPS[d.trip], null, true), date: d.date, timePick: d.time,
      pax: paxText(d.pax, true), pickup: "", price: price ? I.money(price, true) : "báo giá riêng",
      note: "Hành lý: " + bagsText(d.bags, true) + ". Ngôn ngữ web: " + I.lang + ". " + d.note,
      via: via, message: compose(d, true)
    });
  }

  function trackLead(d) {
    if (!window.TP_TRACK) { return; }
    window.TP_TRACK.lead({ route: I.place(d.from, false, true) + " đi " + I.place(d.to, false, true), car: carName(d.car, true), value: listedPrice(d) });
  }

  function submit(form, via) {
    var d = formData(form);
    if (!validate(form, d)) { focusFirstError(form); return; }
    var msg = message(d);
    var mailed = sendToInbox(d, via);
    trackLead(d);
    if (via === "email") {
      $$('button[type="submit"]', form).forEach(function (b) { b.disabled = true; });
      mailed.then(function (sent) {
        $$('button[type="submit"]', form).forEach(function (b) { b.disabled = false; });
        showOk(sent ? t("ok_sent") : t("ok_fail", { x: "+84 964 559 794" }));
      });
      return;
    }
    if (via === "whatsapp") {
      window.open("https://wa.me/" + C.brand.whatsapp + "?text=" + encodeURIComponent(msg), "_blank", "noopener");
      showOk(t("ok_wa"));
      return;
    }
    copyText(msg).then(function (copied) {
      window.open("https://zalo.me/" + C.brand.zalo, "_blank", "noopener");
      showOk(copied ? t("ok_zalo_copy") : t("ok_zalo_open", { x: msg }));
    });
  }

  function wireBookForm() {
    var form = $("#bookForm"); if (!form) { return; }
    fillPlaces();
    var date = $("#bDate");
    if (date) {
      var now = new Date();
      date.min = new Date(now.getTime() - now.getTimezoneOffset() * 60000).toISOString().slice(0, 10);
    }
    var route = findRoute(urlParam("tuyen"));
    if (route) { $("#bFrom").value = route.from; $("#bTo").value = route.to; }
    var car = urlParam("xe");
    if (car === "4" || car === "7" || car === "16") { setCar(car); }
    renderCarChoices();

    $("#bShow").addEventListener("click", function () { showStep2(form); });
    $("#bSwap").addEventListener("click", function () {
      var a = $("#bFrom"), b = $("#bTo"), x = a.value; a.value = b.value; b.value = x;
      renderCarChoices();
    });
    form.addEventListener("change", function (e) {
      var n = e.target.name;
      if (n === "pax") { var r = $('#bCars input[value="' + carForPax(e.target.value) + '"]'); if (r) { r.checked = true; } }
      if (n === "from" || n === "to" || n === "trip" || n === "pax") { renderCarChoices(); }
      if (n === "date" && e.target.value) { setErr(form, "date", ""); }
    });

    var via = "zalo";
    $$('button[type="submit"]', form).forEach(function (b) {
      b.addEventListener("click", function () { via = b.getAttribute("data-via") || "zalo"; });
    });
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var step = $("#bStep2");
      if (step && step.hidden) { showStep2(form); return; }
      submit(form, via);
    });
  }

  /* ---------------------------------------------------------------- nút trên thẻ */
  function wireCardButtons() {
    document.addEventListener("click", function (e) {
      var r = e.target.closest("[data-route]");
      if (r) { pickRoute(r.getAttribute("data-route")); return; }
      var c = e.target.closest("[data-car]");
      if (c) { pickCar(c.getAttribute("data-car")); }
    });
  }

  /* ---------------------------------------------------------------- menu, ngôn ngữ, đầu trang */
  function wireHeader() {
    var hdr = $("#hdr"), nav = $("#mainNav"), toggle = $("#navToggle");
    if (toggle && nav) {
      toggle.addEventListener("click", function () {
        var open = !nav.classList.contains("is-open");
        nav.classList.toggle("is-open", open);
        toggle.setAttribute("aria-expanded", open ? "true" : "false");
      });
      nav.addEventListener("click", function (e) { if (e.target.closest("a")) { nav.classList.remove("is-open"); toggle.setAttribute("aria-expanded", "false"); } });
    }
    var btn = $("#langBtn"), list = $("#langList");
    if (btn && list) {
      var setOpen = function (open) { list.hidden = !open; btn.setAttribute("aria-expanded", open ? "true" : "false"); };
      btn.addEventListener("click", function (e) { e.stopPropagation(); setOpen(list.hidden); });
      document.addEventListener("click", function (e) { if (!e.target.closest("#langBox")) { setOpen(false); } });
      document.addEventListener("keydown", function (e) { if (e.key === "Escape") { setOpen(false); } });
      /* Giữ tham số (?tuyen=...) khi đổi ngôn ngữ. */
      $$("a", list).forEach(function (a) { a.href = a.getAttribute("href") + window.location.search; });
    }
    if (hdr) {
      var onScroll = function () { hdr.classList.toggle("is-scrolled", window.scrollY > 8); };
      window.addEventListener("scroll", onScroll, { passive: true });
      onScroll();
    }
  }

  /* ---------------------------------------------------------------- lọc ảnh */
  function wireGallery() {
    $$(".chips").forEach(function (group) {
      var shots = $$(".shot", group.parentNode);
      group.addEventListener("click", function (e) {
        var chip = e.target.closest(".chip"); if (!chip) { return; }
        var f = chip.getAttribute("data-filter");
        $$(".chip", group).forEach(function (c) { c.setAttribute("aria-pressed", c === chip ? "true" : "false"); });
        shots.forEach(function (s) { s.hidden = f !== "all" && s.getAttribute("data-cat") !== f; });
      });
    });
  }

  renderRoutes();
  renderCars();
  renderPrices();
  wireBookForm();
  wireCardButtons();
  wireHeader();
  wireGallery();
})();
