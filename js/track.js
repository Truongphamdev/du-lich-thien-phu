/* ==========================================================================
   track.js — Đo lường cho quảng cáo. Nạp Facebook Pixel và Google tag khi
   content.js → brand.tracking có ID; đọc UTM từ URL và nhớ trong phiên để
   gắn vào yêu cầu đặt xe; bắn Lead khi khách gửi form, Contact khi bấm Gọi/Zalo/WhatsApp.
   ========================================================================== */
(function () {
  "use strict";
  var UTM_KEYS = ["utm_source", "utm_medium", "utm_campaign", "utm_content", "utm_term", "fbclid", "gclid"];
  var STORE_KEY = "tp_utm";
  var C = window.TP_CONTENT;
  var T = (C && C.brand && C.brand.tracking) || {};

  /** Đọc UTM từ URL; có thì lưu sessionStorage để trang sau vẫn nhớ nguồn. */
  function readUtm() {
    var q = new URLSearchParams(location.search), found = {};
    UTM_KEYS.forEach(function (k) { if (q.get(k)) { found[k] = q.get(k); } });
    try {
      if (Object.keys(found).length) { sessionStorage.setItem(STORE_KEY, JSON.stringify(found)); return found; }
      return JSON.parse(sessionStorage.getItem(STORE_KEY) || "{}");
    } catch (e) { return found; }
  }

  function loadScript(src) {
    var s = document.createElement("script"); s.async = true; s.src = src; document.head.appendChild(s);
  }

  function initFacebook(id) {
    /* Đoạn khởi tạo chuẩn của Meta Pixel, rút gọn. */
    var f = window.fbq = function () { f.callMethod ? f.callMethod.apply(f, arguments) : f.queue.push(arguments); };
    if (!window._fbq) { window._fbq = f; }
    f.push = f; f.loaded = true; f.version = "2.0"; f.queue = [];
    loadScript("https://connect.facebook.net/en_US/fbevents.js");
    f("init", id); f("track", "PageView");
  }

  /** Thẻ Google đã nạp sẵn trong <head> mỗi trang (gtag có sẵn). Trang nào thiếu thì tự tạo
      gtag để sự kiện không lỗi. Có mã Analytics thì khai báo thêm. */
  function initGoogle(gaId) {
    window.dataLayer = window.dataLayer || [];
    if (!window.gtag) { window.gtag = function () { window.dataLayer.push(arguments); }; }
    if (gaId) {
      loadScript("https://www.googletagmanager.com/gtag/js?id=" + encodeURIComponent(gaId));
      window.gtag("config", gaId);
    }
  }

  /** Bắn sự kiện Lead sang các nền tảng đang bật. info: { route, car, price }. */
  function lead(info) {
    info = info || {};
    if (window.fbq && T.fbPixel) {
      window.fbq("track", "Lead", { content_name: info.route || "", content_category: info.car || "", currency: "VND", value: info.value || 0 });
    }
    if (window.gtag && T.gaId) {
      window.gtag("event", "generate_lead", { route: info.route || "", car: info.car || "", currency: "VND", value: info.value || 0 });
    }
    if (window.gtag && T.adsLead) {
      window.gtag("event", "conversion", { send_to: T.adsLead, currency: "VND", value: info.value || 0 });
    }
  }

  /** Kênh liên hệ của một link: "call" (tel:), "zalo", "whatsapp"; không phải thì null. */
  function contactChannel(href) {
    if (!href) { return null; }
    if (href.indexOf("tel:") === 0) { return "call"; }
    if (href.indexOf("zalo.me") > -1) { return "zalo"; }
    if (href.indexOf("wa.me") > -1 || href.indexOf("whatsapp") > -1) { return "whatsapp"; }
    return null;
  }

  /** Bắn sự kiện Contact khi khách bấm Gọi / Zalo / WhatsApp, để Events Manager
      đếm được bao nhiêu người vào web rồi liên hệ, không chỉ bao nhiêu người gửi form. */
  function contact(channel) {
    var page = location.pathname.replace(/^\/|\.html$/g, "") || "trang-chu";
    if (window.fbq && T.fbPixel) { window.fbq("track", "Contact", { content_name: channel, content_category: page }); }
    if (window.gtag && T.gaId) { window.gtag("event", "contact", { channel: channel, page: page }); }
    if (window.gtag && T.adsContact) { window.gtag("event", "conversion", { send_to: T.adsContact }); }
  }

  function wireContactClicks() {
    document.addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest("a[href]"); if (!a) { return; }
      var ch = contactChannel(a.getAttribute("href")); if (ch) { contact(ch); }
    }, true);
  }

  if (T.fbPixel) { initFacebook(T.fbPixel); }
  initGoogle(T.gaId);
  wireContactClicks();
  window.TP_TRACK = { utm: readUtm, lead: lead, contact: contact };
})();
