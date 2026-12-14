/* ==========================================================================
   booking.js — Cửa sổ "Hoàn tất đặt xe" (giống web mẫu). Khung HTML do
   scripts/build.py dựng sẵn (<dialog id="bm">), file này điền và xử lý gửi:
   luôn gửi bản tiếng Việt về Sheet/email (mail.js), rồi tuỳ cách liên hệ
   khách chọn mà mở WhatsApp / Zalo với tin soạn sẵn.
   ========================================================================== */
(function () {
  "use strict";
  var C = window.TP_CONTENT, I = window.TP_I18N, A = window.TP_APP;
  var dlg = document.getElementById("bm");
  if (!C || !I || !A || !dlg || typeof dlg.showModal !== "function") { return; }
  var t = I.t;
  var $ = function (s) { return dlg.querySelector(s); };
  var form = $("#bmForm");
  var TRIPS = { "1c": "trip_1c", "kh": "trip_kh" };

  /* Chuyến đang đặt: loại xe và tuyến (đổi được trong cửa sổ nếu chưa chọn tuyến). */
  var M = { car: "4", routeSet: false };
  var lastFocus = null;

  function today() {
    var now = new Date();
    return new Date(now.getTime() - now.getTimezoneOffset() * 60000).toISOString().slice(0, 10);
  }

  function val(name) { var el = form.elements[name]; return el ? String(el.value || "").trim() : ""; }
  function radio(name) { var el = form.querySelector('input[name="' + name + '"]:checked'); return el ? el.value : ""; }

  /** "3 khách" / "1 passenger" / "пассажиров: 3". */
  /** Số nhiều tiếng Nga: 1 пассажир, 2 пассажира, 5 пассажиров. */
  function ru(n, one, few, many) {
    var a = n % 10, b = n % 100;
    return n + " " + (a === 1 && b !== 11 ? one : a >= 2 && a <= 4 && (b < 12 || b > 14) ? few : many);
  }
  function paxText(n, forceVi) {
    if (!forceVi && I.lang === "ru") { return ru(parseInt(n, 10), "пассажир", "пассажира", "пассажиров"); }
    return String(n) === "1" ? t("pax_1", null, forceVi) : t("pax_n", { n: n }, forceVi);
  }
  function bagsText(n, forceVi) {
    if (String(n) === "0") { return t("bags_none", null, forceVi); }
    if (!forceVi && I.lang === "ru") { return ru(parseInt(n, 10), "чемодан", "чемодана", "чемоданов"); }
    return String(n) === "1" ? t("bags_1", null, forceVi) : t("bags_n", { n: n }, forceVi);
  }

  function data() {
    var cc = val("cc"), raw = val("phone");
    var local = cc === "+84" ? raw.replace(/^0/, "") : raw;
    return {
      car: M.car, from: val("from"), to: val("to"), trip: radio("trip") === "kh" ? "kh" : "1c",
      date: val("date"), time: val("time"), rdate: val("rdate"), rtime: val("rtime"),
      pick: val("pick"), drop: val("drop"), flight: val("flight"), pax: val("pax"), bags: val("bags"),
      name: val("name"), phone: raw ? cc + " " + local : "", phoneRaw: raw, email: val("email"),
      via: radio("via") || "whatsapp", note: val("note"), trap: val("website")
    };
  }

  function price(d) { return A.priceOf(A.matchRoute(d.from, d.to), d.car, d.trip); }

  /* ---------------------------------------------------------------- phần tóm tắt trên cùng */
  function renderSummary() {
    var d = data(), car = A.findCar(d.car), p = price(d);
    $("#bmImg").src = "/" + car.photo;
    $("#bmRoute").innerHTML = A.esc(I.place(d.from, true)) + ' <span aria-hidden="true">→</span> ' + A.esc(I.place(d.to, true));
    $("#bmCar").textContent = A.carName(d.car) + " – " + (car.seats === 4 ? t("seats_4") : t("seats_n", { n: car.seats })) +
      " · " + t(d.trip === "kh" ? "lab_round" : "lab_oneway");
    $("#bmPrice").textContent = p ? I.money(p) : t("on_request");
    $("#bmUsd").textContent = I.usd(p);
    $("#bmPick").placeholder = t("ph_pick", { x: I.place(d.from) });
    $("#bmDrop").placeholder = t("ph_drop", { x: I.place(d.to) });
    $("#bmReturn").hidden = d.trip !== "kh";
  }

  /** Ô số khách chỉ tới sức chứa của xe đã chọn. */
  function fillPax(max, want) {
    var sel = form.elements.pax, n = Math.min(Math.max(parseInt(want, 10) || 1, 1), max), html = "";
    for (var i = 1; i <= max; i++) {
      html += '<option value="' + i + '"' + (i === n ? " selected" : "") + ">" + A.esc(paxText(i)) + "</option>";
    }
    sel.innerHTML = html;
  }

  /** Mở cửa sổ cho một loại xe, điền sẵn những gì khách đã chọn ở form đầu trang. */
  function open(o) {
    var car = A.findCar(o.car);
    M.car = car.id; M.routeSet = !!o.routeSet;
    showDone(false);
    A.fillPlaceSelect(form.elements.from, o.from);
    A.fillPlaceSelect(form.elements.to, o.to);
    $("#bmRouteBox").hidden = M.routeSet;
    var tr = form.querySelector('input[name="trip"][value="' + (o.trip === "kh" ? "kh" : "1c") + '"]'); if (tr) { tr.checked = true; }
    form.elements.date.min = today(); form.elements.rdate.min = today();
    if (o.date) { form.elements.date.value = o.date; }
    if (o.time) { form.elements.time.value = o.time; }
    fillPax(car.pax, o.pax);
    if (o.bags) { form.elements.bags.value = o.bags; }
    ["from", "to", "date", "time", "rdate", "pick", "drop", "name", "phone", "email"].forEach(function (n) { A.setErr(form, n, ""); });
    renderSummary();
    lastFocus = document.activeElement;
    dlg.showModal();
    var first = M.routeSet ? form.elements.date : form.elements.from;
    if (first) { first.focus(); }
  }

  function close() { if (dlg.open) { dlg.close(); } }

  /* ---------------------------------------------------------------- kiểm tra */
  function validate(d) {
    var errs = {};
    if (d.from === d.to && d.from !== A.OTHER_PLACE) { errs.to = t("err_same"); }
    if (!d.date) { errs.date = t("err_date"); }
    if (!d.time) { errs.time = t("err_time"); }
    if (d.trip === "kh" && d.rdate && d.rdate < d.date) { errs.rdate = t("err_rdate"); }
    if (d.pick.length < 3) { errs.pick = t("err_pick"); }
    if (d.drop.length < 3) { errs.drop = t("err_drop"); }
    if (d.name.length < 2) { errs.name = t("err_name"); }
    var digits = d.phoneRaw.replace(/\D/g, "");
    if (!/^[\d\s().+-]+$/.test(d.phoneRaw) || digits.length < 7 || digits.length > 15) { errs.phone = t("err_phone"); }
    var needMail = I.lang !== "vi" || d.via === "email";
    if ((needMail || d.email) && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(d.email)) { errs.email = t("err_email"); }
    ["to", "date", "time", "rdate", "pick", "drop", "name", "phone", "email"].forEach(function (n) { A.setErr(form, n, errs[n] || ""); });
    var bad = form.querySelector('[aria-invalid="true"]');
    if (bad) { bad.focus(); }
    return !bad;
  }

  /* ---------------------------------------------------------------- tin nhắn */
  function fmtDate(s) { return s ? s.split("-").reverse().join("/") : ""; }

  /** Tin nhắn đặt xe. `forceVi`: bản tiếng Việt để chủ xe đọc. */
  function compose(d, forceVi) {
    var tt = function (k, v) { return t(k, v, forceVi); };
    var p = price(d);
    var out = tt("msg_hello") + " " + A.carName(d.car, forceVi) + " " + tt("msg_from") + " " + I.place(d.from, false, forceVi) + " " +
      tt("msg_to") + " " + I.place(d.to, false, forceVi) + " (" + tt(TRIPS[d.trip]) + "), " + tt("msg_on") + " " + fmtDate(d.date) +
      " " + tt("msg_at") + " " + d.time + ".";
    if (d.trip === "kh" && d.rdate) { out += " " + tt("msg_return") + ": " + fmtDate(d.rdate) + (d.rtime ? " " + d.rtime : "") + "."; }
    out += "\n" + tt("msg_pick") + ": " + d.pick + "\n" + tt("msg_drop") + ": " + d.drop;
    if (d.flight) { out += "\n" + tt("msg_flight") + ": " + d.flight; }
    out += "\n" + paxText(d.pax, forceVi) + ", " + tt("msg_bags") + ": " + bagsText(d.bags, forceVi);
    out += "\n" + tt("msg_price") + ": " + (p ? I.money(p, forceVi) : tt("on_request"));
    out += "\n" + tt("msg_name") + ": " + d.name + "\n" + tt("msg_phone") + ": " + d.phone;
    if (d.email) { out += "\nEmail: " + d.email; }
    out += "\n" + tt("msg_contact") + ": " + tt("via_" + d.via);
    if (d.note) { out += "\n" + tt("msg_note") + ": " + d.note; }
    return out;
  }

  /** Tin gửi đi: tiếng Việt giữ nguyên; tiếng Anh/Nga kèm bản tiếng Việt cho chủ xe. */
  function message(d) {
    return I.lang === "vi" ? compose(d, true) : compose(d, false) + "\n\n[VI]\n" + compose(d, true);
  }

  /** Gửi bản tiếng Việt về Sheet/email. Apps Script có cột cố định nên phần mới gộp vào Điểm đón / Ghi chú. */
  function sendToInbox(d) {
    if (!window.TP_MAIL) { return Promise.resolve(false); }
    var p = price(d);
    var extra = [
      d.flight ? "Chuyến bay: " + d.flight : "",
      d.trip === "kh" && d.rdate ? "Chiều về: " + fmtDate(d.rdate) + " " + d.rtime : "",
      "Hành lý: " + (d.bags === "0" ? "không có" : d.bags + " vali"),
      d.email ? "Email: " + d.email : "",
      "Ngôn ngữ web: " + I.lang,
      d.note ? "Ghi chú: " + d.note : ""
    ].filter(Boolean).join(". ");
    return window.TP_MAIL.send({
      name: d.name, phone: d.phone, route: I.place(d.from, false, true) + " đi " + I.place(d.to, false, true),
      car: A.carName(d.car, true), trip: t(TRIPS[d.trip], null, true), date: d.date, timePick: d.time,
      pax: d.pax + " khách", pickup: "Đón: " + d.pick + " · Trả: " + d.drop, price: p ? I.money(p, true) : "báo giá riêng",
      note: extra, via: t("via_" + d.via, null, true), message: compose(d, true)
    });
  }

  function trackLead(d) {
    if (!window.TP_TRACK) { return; }
    window.TP_TRACK.lead({ route: I.place(d.from, false, true) + " đi " + I.place(d.to, false, true), car: A.carName(d.car, true), value: price(d) });
  }

  function copyText(s) {
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(s).then(function () { return true; }, function () { return false; });
    }
    return Promise.resolve(false);
  }

  /* ---------------------------------------------------------------- gửi */
  function showDone(on, text, msg) {
    $("#bmBody").hidden = !!on;
    $("#bmDone").hidden = !on;
    if (!on) { return; }
    $("#bmDoneText").textContent = text;
    $("#bmDoneWa").href = "https://wa.me/" + C.brand.whatsapp + "?text=" + encodeURIComponent(msg);
    $("#bmDone").focus();
  }

  function submit(e) {
    e.preventDefault();
    var d = data();
    if (d.trap) { showDone(true, t("ok_sent"), ""); return; }
    if (!validate(d)) { return; }
    var msg = message(d);
    var btn = $("#bmSend");
    btn.disabled = true;
    var mailed = sendToInbox(d);
    trackLead(d);
    if (d.via === "whatsapp") {
      window.open("https://wa.me/" + C.brand.whatsapp + "?text=" + encodeURIComponent(msg), "_blank", "noopener");
      btn.disabled = false;
      showDone(true, t("ok_wa"), msg);
      return;
    }
    if (d.via === "zalo") {
      copyText(msg).then(function (copied) {
        window.open("https://zalo.me/" + C.brand.zalo, "_blank", "noopener");
        btn.disabled = false;
        showDone(true, copied ? t("ok_zalo_copy") : t("ok_zalo_open", { x: msg }), msg);
      });
      return;
    }
    mailed.then(function (sent) {
      btn.disabled = false;
      if (!sent) { showDone(true, t("ok_fail", { x: "+84 964 559 794" }), msg); return; }
      showDone(true, d.via === "email" ? t("ok_email", { x: d.email }) : t("ok_phone", { x: d.phone }), msg);
    });
  }

  /* ---------------------------------------------------------------- nối sự kiện */
  form.addEventListener("submit", submit);
  form.addEventListener("change", function (e) {
    var n = e.target.name;
    if (n === "from" || n === "to" || n === "trip") { renderSummary(); }
    if (n && e.target.getAttribute("aria-invalid")) { A.setErr(form, n, ""); }
  });
  $("#bmClose").addEventListener("click", close);
  $("#bmDoneClose").addEventListener("click", close);
  $("#bmChange").addEventListener("click", function () { close(); A.scrollToCars(); });
  /* Bấm ra ngoài khung thì đóng. */
  dlg.addEventListener("click", function (e) { if (e.target === dlg) { close(); } });
  dlg.addEventListener("close", function () { if (lastFocus && lastFocus.focus) { lastFocus.focus({ preventScroll: true }); } });

  window.TP_BOOKING = { open: open, close: close };
})();
