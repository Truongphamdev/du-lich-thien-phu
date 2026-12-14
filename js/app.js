/* ==========================================================================
   app.js — Thiên Phú Travel. Vẽ các khối lấy dữ liệu từ content.js (thẻ tuyến,
   thẻ xe, bảng giá), luồng đặt xe giống web mẫu:
     1. Form đầu trang chọn tuyến → "Xem xe & giá"
     2. Khối đội xe đổi thành "Giá cho tuyến X → Y" (một chiều / khứ hồi)
     3. "Chọn xe" mở cửa sổ "Hoàn tất đặt xe" (js/booking.js)
   Cùng menu, chọn ngôn ngữ, lọc ảnh. Chữ theo ngôn ngữ lấy từ i18n.js.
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

  /** Tham số trên URL, ví dụ /dat-xe?tuyen=dl-nt */
  function urlParam(name) {
    try { return new URLSearchParams(window.location.search).get(name) || ""; } catch (e) { return ""; }
  }

  function findRoute(id) { return C.routes.filter(function (r) { return r.id === id; })[0] || null; }
  function findCar(id) { return C.cars.filter(function (c) { return c.id === id; })[0] || C.cars[0]; }

  /** Tên loại xe theo ngôn ngữ; `forceVi` để ghép tin nhắn tiếng Việt cho chủ xe. */
  function carName(id, forceVi) { return t("car_" + id, null, forceVi); }

  /** Điểm quy về điểm tính giá (sân bay Tân Sơn Nhất tính như TP.HCM). */
  function canon(p) { return (C.aliases && C.aliases[p]) || p; }

  /** Danh sách địa điểm cho ô Điểm đón / Điểm trả: theo thứ tự trong bảng tuyến, điểm phụ đứng sau điểm gốc. */
  function places() {
    var seen = {}, out = [];
    var add = function (p) {
      if (seen[p]) { return; }
      seen[p] = true; out.push(p);
      Object.keys(C.aliases || {}).forEach(function (a) { if (C.aliases[a] === p) { add(a); } });
    };
    C.routes.forEach(function (r) { add(r.from); add(r.to); });
    return out.concat([OTHER_PLACE]);
  }

  /** Tuyến có giá niêm yết giữa hai điểm, chiều nào cũng được; không có thì null. */
  function matchRoute(from, to) {
    var a = canon(from), b = canon(to);
    return C.routes.filter(function (r) {
      return (r.from === a && r.to === b) || (r.from === b && r.to === a);
    })[0] || null;
  }

  /** Giá một loại xe trên một tuyến; khứ hồi = giá một chiều × 2 (như web mẫu). Không có giá thì 0. */
  function priceOf(route, carId, trip) {
    var one = route && route.price[carId] ? route.price[carId] : 0;
    return trip === "kh" ? one * 2 : one;
  }

  /** Giá thấp nhất của một loại xe trên mọi tuyến. */
  function cheapest(carId) {
    return C.routes.reduce(function (m, r) {
      var p = r.price[carId]; return p && (!m || p < m) ? p : m;
    }, 0);
  }

  function routeHref(r) { return I.path("/tuyen/" + r.slug); }

  function moneyHtml(n) {
    var u = I.usd(n);
    return I.money(n) + (u ? ' <small class="usd">' + esc(u) + "</small>" : "");
  }

  /* ---------------------------------------------------------------- trạng thái chuyến đang xem */
  /* routeSet: đã chọn tuyến (bấm "Xem xe & giá", bấm thẻ tuyến, hoặc đang ở trang riêng của tuyến). */
  var S = { from: "", to: "", trip: "1c", pax: 2, date: "", time: "", bags: "2", routeSet: false };

  /* ---------------------------------------------------------------- thẻ tuyến */
  function routeCard(r) {
    return '<article class="route">' +
      '<a class="route__img" href="' + esc(routeHref(r)) + '" tabindex="-1" aria-hidden="true"><img src="/' + esc(r.photo) + '" alt="" width="800" height="600" loading="lazy"></a>' +
      '<div class="route__body"><h3><a href="' + esc(routeHref(r)) + '"><span>' + esc(I.place(r.from, true)) + '</span><small>' + esc(I.place(r.to, true)) + '</small></a></h3>' +
      '<p class="route__meta">' + ICON_CLOCK + esc(I.duration(r.hours)) + ' · ' + esc(I.km(r.km)) + '</p>' +
      '<p class="route__meta">' + ICON_TAG + t("from") + ' <b>' + I.money(r.price[4]) + '</b></p>' +
      '<button type="button" class="btn btn--sun btn--sm" data-route="' + esc(r.id) + '">' + t("view_prices") + ICON_ARROW + '</button>' +
      '</div></article>';
  }

  function renderRoutes() {
    $$(".routes").forEach(function (host) {
      var mode = host.getAttribute("data-mode");
      var list = mode === "featured" ? (C.popular || []).map(findRoute).filter(Boolean)
        : mode === "ids" ? (host.getAttribute("data-ids") || "").split(",").map(findRoute).filter(Boolean)
        : C.routes;
      host.innerHTML = list.map(routeCard).join("");
    });
  }

  /* ---------------------------------------------------------------- khối đội xe */
  function banner(route) {
    var note = !route ? t("note_noroute") : S.trip === "kh" ? t("note_kh") : t("note_ok");
    var btn = function (v, k) {
      return '<button type="button" data-trip="' + v + '" aria-pressed="' + (S.trip === v ? "true" : "false") + '">' + t(k) + "</button>";
    };
    return '<div class="pfor"><div><p class="pfor__lab">' + t("prices_for") + '</p>' +
      '<p class="pfor__route">' + esc(I.place(S.from, true)) + ' <span aria-hidden="true">→</span> ' + esc(I.place(S.to, true)) + "</p></div>" +
      '<div class="pfor__trip" role="group">' + btn("1c", "lab_oneway") + btn("kh", "lab_round") + "</div>" +
      '<p class="pfor__note">' + esc(note) + "</p></div>";
  }

  function carCard(c, route) {
    var seats = c.seats === 4 ? t("seats_4") : t("seats", { n: c.seats });
    var fits = !S.routeSet || c.pax >= S.pax;
    var price;
    if (!S.routeSet) {
      var low = cheapest(c.id);
      price = '<p class="car__from">' + t("from") + '</p><p class="car__price">' + (low ? moneyHtml(low) : t("ask_quote")) + "</p>";
    } else {
      var p = priceOf(route, c.id, S.trip);
      price = '<p class="car__from">' + t(S.trip === "kh" ? "lab_round" : "lab_oneway") + '</p><p class="car__price">' +
        (!fits ? '<span class="car__off">' + esc(t("too_small", { n: S.pax })) + "</span>" : p ? moneyHtml(p) : t("on_request")) + "</p>";
    }
    return '<article class="car' + (fits ? "" : " is-off") + '"><div class="car__top"><span class="car__badge">' + esc(carName(c.id)) + '</span>' +
      '<span class="car__seats">' + ICON_USERS + esc(seats) + "</span></div>" +
      '<img src="/' + esc(c.photo) + '" alt="' + esc(carName(c.id)) + '" width="800" height="480" loading="lazy">' +
      '<p class="car__bags">' + ICON_BAG + esc(t("bags_" + c.id)) + "</p>" + price +
      '<button type="button" class="btn btn--sun" data-car="' + esc(c.id) + '"' + (fits ? "" : " disabled") + ">" + t("select_car") + ICON_ARROW + "</button></article>";
  }

  function renderCars() {
    var host = $("#carGrid"); if (!host) { return; }
    var route = S.routeSet ? matchRoute(S.from, S.to) : null;
    var top = $("#carFor"), hint = $("#carHint");
    if (top) { top.innerHTML = S.routeSet ? banner(route) : ""; }
    if (hint) { hint.hidden = S.routeSet; }
    host.innerHTML = C.cars.map(function (c) { return carCard(c, route); }).join("");
  }

  /* ---------------------------------------------------------------- bảng giá */
  function renderPrices() {
    var body = $("#priceBody"); if (!body) { return; }
    body.innerHTML = C.routes.map(function (r) {
      return '<tr><td><a href="' + esc(routeHref(r)) + '"><b>' + esc(I.place(r.from, true)) + " ⇄ " + esc(I.place(r.to, true)) + "</b></a></td>" +
        "<td>" + esc(I.km(r.km)) + " · " + esc(I.duration(r.hours)) + "</td>" +
        C.cars.map(function (c) {
          return '<td class="num" data-label="' + esc(carName(c.id)) + '">' + (r.price[c.id] ? I.money(r.price[c.id]) : "<small>" + t("on_request") + "</small>") + "</td>";
        }).join("") +
        '<td><button type="button" class="btn btn--sun btn--sm" data-route="' + esc(r.id) + '">' + t("book") + "</button></td></tr>";
    }).join("");
  }

  /* ---------------------------------------------------------------- form đầu trang */
  function fillPlaceSelect(sel, value) {
    if (!sel) { return; }
    sel.innerHTML = places().map(function (p) {
      return '<option value="' + esc(p) + '">' + esc(I.place(p)) + "</option>";
    }).join("");
    if (value) { sel.value = value; }
  }

  function setErr(form, name, msg) {
    var p = $('[data-err="' + name + '"]', form), input = $('[name="' + name + '"]', form);
    if (p) { p.textContent = msg || ""; }
    if (input) { if (msg) { input.setAttribute("aria-invalid", "true"); } else { input.removeAttribute("aria-invalid"); } }
  }

  /** Đọc form đầu trang vào trạng thái S. */
  function readHero() {
    var form = $("#bookForm"); if (!form) { return; }
    var fd = new FormData(form);
    S.from = String(fd.get("from") || ""); S.to = String(fd.get("to") || "");
    S.trip = fd.get("trip") === "kh" ? "kh" : "1c";
    S.pax = parseInt(fd.get("pax"), 10) || 1;
    S.bags = String(fd.get("bags") || "0");
    S.date = String(fd.get("date") || ""); S.time = String(fd.get("time") || "");
  }

  /** Ghi trạng thái S ngược lên form đầu trang (khi chọn tuyến từ thẻ hoặc bảng giá). */
  function writeHero() {
    var form = $("#bookForm"); if (!form) { return; }
    $("#bFrom").value = S.from; $("#bTo").value = S.to;
    var r = $('input[name="trip"][value="' + S.trip + '"]', form); if (r) { r.checked = true; }
  }

  function scrollToCars() {
    var sec = $("#dong-xe"); if (sec) { sec.scrollIntoView({ behavior: "smooth", block: "start" }); }
  }

  /** Bấm "Xem xe & giá": kiểm tra tuyến rồi hiện giá theo tuyến ở khối đội xe. */
  function showPrices() {
    var form = $("#bookForm"); readHero();
    var ok = S.from !== S.to || S.from === OTHER_PLACE;
    setErr(form, "to", ok ? "" : t("err_same"));
    if (!ok) { $("#bTo").focus(); return; }
    S.routeSet = true;
    renderCars();
    scrollToCars();
  }

  /** Chọn một tuyến có sẵn (thẻ tuyến, bảng giá). Trang không có khối đội xe thì mở trang riêng của tuyến. */
  function chooseRoute(id) {
    var r = findRoute(id), grid = $("#carGrid"); if (!r) { return; }
    if (!grid || grid.getAttribute("data-route")) { window.location.href = routeHref(r); return; }
    readHero();
    S.from = r.from; S.to = r.to; S.routeSet = true;
    writeHero(); renderCars(); scrollToCars();
  }

  function wireHero() {
    var form = $("#bookForm");
    var grid = $("#carGrid");
    var fixed = grid && findRoute(grid.getAttribute("data-route") || "");
    if (fixed) { S.from = fixed.from; S.to = fixed.to; S.routeSet = true; }
    if (!form) { return; }
    var first = findRoute(urlParam("tuyen")) || findRoute((C.popular || [])[0]) || C.routes[0];
    fillPlaceSelect($("#bFrom"), first.from);
    fillPlaceSelect($("#bTo"), first.to);
    var date = $("#bDate");
    if (date) {
      var now = new Date();
      date.min = new Date(now.getTime() - now.getTimezoneOffset() * 60000).toISOString().slice(0, 10);
    }
    readHero();
    if (urlParam("tuyen")) { S.routeSet = true; }

    $("#bShow").addEventListener("click", showPrices);
    form.addEventListener("submit", function (e) { e.preventDefault(); showPrices(); });
    $("#bSwap").addEventListener("click", function () {
      var a = $("#bFrom"), b = $("#bTo"), x = a.value; a.value = b.value; b.value = x;
      readHero(); if (S.routeSet) { renderCars(); }
    });
    form.addEventListener("change", function (e) {
      readHero();
      if (e.target.name === "to" || e.target.name === "from") { setErr(form, "to", ""); }
      if (S.routeSet) { renderCars(); }
    });
  }

  /** Đổi một chiều / khứ hồi từ khung "Giá cho tuyến". */
  function setTrip(v) {
    S.trip = v === "kh" ? "kh" : "1c";
    writeHero(); renderCars();
  }

  /* ---------------------------------------------------------------- nút trên thẻ */
  function wireButtons() {
    document.addEventListener("click", function (e) {
      var tr = e.target.closest("[data-trip]");
      if (tr) { setTrip(tr.getAttribute("data-trip")); return; }
      var r = e.target.closest("[data-route]");
      if (r && r.tagName === "BUTTON") { chooseRoute(r.getAttribute("data-route")); return; }
      var c = e.target.closest("[data-car]");
      if (c && window.TP_BOOKING) {
        readHero();
        window.TP_BOOKING.open({ car: c.getAttribute("data-car"), from: S.from, to: S.to, trip: S.trip, pax: S.pax, bags: S.bags, date: S.date, time: S.time, routeSet: S.routeSet });
      }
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

  /* Hàm dùng chung cho booking.js. */
  window.TP_APP = {
    esc: esc, findCar: findCar, carName: carName, places: places, matchRoute: matchRoute, priceOf: priceOf,
    fillPlaceSelect: fillPlaceSelect, setErr: setErr, scrollToCars: scrollToCars, OTHER_PLACE: OTHER_PLACE
  };

  renderRoutes();
  wireHero();
  renderCars();
  renderPrices();
  wireButtons();
  wireHeader();
  wireGallery();
})();
