#!/usr/bin/env python3
"""Dựng toàn bộ trang web tĩnh cho 3 ngôn ngữ (Việt, Anh, Nga).

Trang tiếng Việt ghi ở thư mục gốc (index.html, bang-gia.html...), tiếng Anh ở en/,
tiếng Nga ở ru/. Chữ cố định trên trang nằm trong scripts/i18n_text.py; giá, tuyến
và loại xe nằm trong js/content.js và được js/app.js vẽ ra lúc chạy.

Chạy lại mỗi khi sửa chữ trên trang hoặc khung trang:
    python3 scripts/build.py
"""
from __future__ import annotations

import html
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from i18n_text import FAQ, INCL, PAGE_META, QUOTES, SERVICES, STR, VALUES, WHY  # noqa: E402
from pages_more import MorePages, dynamic_pages  # noqa: E402
from site_data import ROUTES, ru_plural  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://phucphucar.com"
LANGS = ("vi", "en", "ru")
PAGES = ("index", "tuyen", "bang-gia", "cam-nang", "dat-xe", "gioi-thieu", "lien-he")
N_ROUTES = str(len(ROUTES))
# "24 маршрута" / "25 маршрутов": số nhiều tiếng Nga theo số tuyến.
N_ROUTES_RU = f"{len(ROUTES)} {ru_plural(len(ROUTES), 'маршрут', 'маршрута', 'маршрутов')}"
OG_LOCALE = {"vi": "vi_VN", "en": "en_US", "ru": "ru_RU"}
LANG_NAME = {"vi": "Tiếng Việt", "en": "English", "ru": "Русский"}

PHONE_TEL = "+84964559794"
PHONE_TXT = "0964 559 794"
PHONE2_TEL = "+84559497866"
PHONE2_TXT = "0559 497 866"
ZALO = "https://zalo.me/0964559794"
WA = "https://wa.me/84964559794"
EMAIL = "phanson25042102@gmail.com"
FACEBOOK = "https://www.facebook.com/share/19cJy7iHVu/?mibextid=wwXIfr"

FAVICON = (
    "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 40 40'%3E"
    "%3Crect width='40' height='40' rx='10' fill='%230B2A5B'/%3E"
    "%3Cpath d='M8 23c4-9 9-13 18-13 3 0 6 1 7 2-2 5-7 9-13 9H8z' fill='%231A63D8'/%3E"
    "%3Cpath d='M8 23h22c0 4-2 6-6 6H14c-4 0-6-2-6-6z' fill='%23FFC61A'/%3E%3C/svg%3E"
)

# ---------------------------------------------------------------- icon (SVG 24x24, vẽ bằng currentColor)
ICON = {
    "pin": '<path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7Zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5Z" fill="currentColor"/>',
    "user": '<path d="M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8Zm0 2c-4 0-8 2-8 5v1h16v-1c0-3-4-5-8-5Z" fill="currentColor"/>',
    "tag": '<path d="M3 12 12 3h8v8l-9 9-8-8Zm13-5a1.5 1.5 0 1 0 0 3 1.5 1.5 0 0 0 0-3Z" fill="currentColor"/>',
    "phone": '<path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z" fill="currentColor"/>',
    "shield": '<path d="M12 2 4 5v6c0 5 3.4 9.4 8 11 4.6-1.6 8-6 8-11V5l-8-3Zm-1.2 14.2-3.5-3.5 1.4-1.4 2.1 2.1 4.9-4.9 1.4 1.4-6.3 6.3Z" fill="currentColor"/>',
    "car": '<path d="M5 11 6.5 6.5A2 2 0 0 1 8.4 5h7.2a2 2 0 0 1 1.9 1.5L19 11a2 2 0 0 1 2 2v4h-2v2h-3v-2H8v2H5v-2H3v-4a2 2 0 0 1 2-2Zm2.1 0h9.8l-1-3.2a1 1 0 0 0-1-.8H9.1a1 1 0 0 0-1 .8L7.1 11ZM6.5 15a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3Zm11 0a1.5 1.5 0 1 0 0-3 1.5 1.5 0 0 0 0 3Z" fill="currentColor"/>',
    "doc": '<path d="M6 2h8l5 5v13a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2Zm7 1.5V8h4.5L13 3.5ZM8 12v2h8v-2H8Zm0 4v2h6v-2H8Z" fill="currentColor"/>',
    "chat": '<path d="M4 3h16a2 2 0 0 1 2 2v11a2 2 0 0 1-2 2H8l-5 4V5a2 2 0 0 1 2-2Zm3 6v2h2V9H7Zm4 0v2h2V9h-2Zm4 0v2h2V9h-2Z" fill="currentColor"/>',
    "plane": '<path d="M21 16v-2l-8-5V3.5a1.5 1.5 0 0 0-3 0V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5l8 2.5Z" fill="currentColor"/>',
    "snow": '<path d="M11 2h2v4.6l2.8-2.8 1.4 1.4L13 9.4V11h1.6l4.2-4.2 1.4 1.4-2.8 2.8H22v2h-4.6l2.8 2.8-1.4 1.4-4.2-4.2H13v1.6l4.2 4.2-1.4 1.4-2.8-2.8V22h-2v-4.6l-2.8 2.8-1.4-1.4 4.2-4.2V13H9.4l-4.2 4.2-1.4-1.4L6.6 13H2v-2h4.6L3.8 8.2l1.4-1.4L9.4 11H11V9.4L6.8 5.2l1.4-1.4L11 6.6V2Z" fill="currentColor"/>',
    "drop": '<path d="M12 2s-7 7.6-7 12.5A7 7 0 0 0 19 14.5C19 9.6 12 2 12 2Zm-3.5 12.5h2a1.5 1.5 0 0 0 1.5 1.5v2a3.5 3.5 0 0 1-3.5-3.5Z" fill="currentColor"/>',
    "spark": '<path d="M12 2l2.2 6.3L20.5 10l-6.3 2.2L12 18.5l-2.2-6.3L3.5 10l6.3-1.7L12 2Zm7 12 1 2.6 2.5.9-2.5 1-1 2.5-1-2.5-2.5-1 2.5-.9 1-2.6Z" fill="currentColor"/>',
    "wrench": '<path d="M21 6.5a5.5 5.5 0 0 1-7.4 5.2L6.5 18.8a2 2 0 1 1-2.8-2.8l7.1-7.1A5.5 5.5 0 0 1 17.5 1.5l-3.3 3.3.5 3 3 .5L21 5l.1 1.5Z" fill="currentColor"/>',
    "clock": '<path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20Zm1 10.4 3.5 2.1-1 1.7L11 13.5V6h2v6.4Z" fill="currentColor"/>',
    "mail": '<path d="M3 5h18a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1Zm9 7.2L4.4 7H4v.9l8 5.5 8-5.5V7h-.4L12 12.2Z" fill="currentColor"/>',
    "calendar": '<path d="M7 2h2v2h6V2h2v2h3a1 1 0 0 1 1 1v15a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1h3V2ZM5 9v10h14V9H5Z" fill="currentColor"/>',
    "bag": '<path d="M9 2h6a1 1 0 0 1 1 1v3h3a2 2 0 0 1 2 2v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h3V3a1 1 0 0 1 1-1Zm1 2v2h4V4h-4Z" fill="currentColor"/>',
    "users": '<path d="M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8Zm7.5 0a3 3 0 1 0 0-6 3 3 0 0 0 0 6ZM9 13c-3.3 0-7 1.7-7 4.5V20h14v-2.5C16 14.7 12.3 13 9 13Zm7.5 0c-.6 0-1.2.1-1.8.2 1.4 1 2.3 2.4 2.3 4.3V20h5v-2.5c0-2.6-2.9-4.5-5.5-4.5Z" fill="currentColor"/>',
    "search": '<path d="M10 3a7 7 0 1 0 4.2 12.6l5.1 5.1 1.4-1.4-5.1-5.1A7 7 0 0 0 10 3Zm0 2a5 5 0 1 1 0 10 5 5 0 0 1 0-10Z" fill="currentColor"/>',
    "swap": '<path d="M4 7h13l-3-3M20 17H7l3 3" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
    "check": '<path d="m5 12.5 4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>',
    "x": '<path d="m6 6 12 12M18 6 6 18" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/>',
    "star": '<path d="m12 2 3 6.9 7.5.7-5.7 5 1.7 7.4L12 18.3 5.5 22l1.7-7.4-5.7-5 7.5-.7L12 2Z" fill="currentColor"/>',
    "wa": '<path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm5.3 13.9c-.2.6-1.3 1.2-1.8 1.3-.5 0-1 .2-3.1-.7-2.6-1.1-4.3-3.8-4.4-4-.1-.2-1-1.4-1-2.6 0-1.3.7-1.9.9-2.2.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .5l-.3.5-.4.5c-.1.1-.3.3-.1.6.2.3.8 1.3 1.6 2.1 1.1 1 2 1.3 2.3 1.4.3.1.5.1.6-.1l.9-1.1c.2-.3.4-.2.6-.1l2 1c.3.1.5.2.5.3.1.1.1.7-.1 1.3Z" fill="currentColor"/>',
    "zalo": '<path d="M12.49 10.27v-.45h1.35v6.32h-.77a.58.58 0 0 1-.58-.57 3.27 3.27 0 0 1-1.94.63 3.28 3.28 0 1 1 0-6.56c.72 0 1.39.23 1.94.63ZM6.92 7.79V8c0 .38-.05.69-.3 1.06l-.03.03-.24.29L2.02 14.8h4.9v.77a.58.58 0 0 1-.58.57H0v-.36c0-.44.11-.64.25-.85L4.86 9.23H.19V7.79h6.73Zm8.55 8.35a.48.48 0 0 1-.48-.48V7.79h1.44v8.35h-.96Zm5.22-6.54a3.3 3.3 0 1 1 0 6.61 3.3 3.3 0 0 1 0-6.61Zm-10.14 5.25a1.93 1.93 0 1 0 0-3.86 1.93 1.93 0 0 0 0 3.86Zm10.14 0a1.94 1.94 0 1 0 0-3.89 1.94 1.94 0 0 0 0 3.89Z" fill="currentColor"/>',
    "fb": '<path d="M13.5 22v-8h2.7l.4-3.2h-3.1V8.8c0-.9.3-1.6 1.6-1.6h1.7V4.4c-.3 0-1.3-.1-2.5-.1-2.4 0-4.1 1.5-4.1 4.2v2.3H7.5V14h2.7v8h3.3Z" fill="currentColor"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
    "chev": '<path d="m6 9 6 6 6-6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
    "arrow": '<path d="M5 12h14m-5-5 5 5-5 5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
}

FLAG = {
    "vi": '<svg class="flag" viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="20" fill="#DA251D"/><path d="m15 4 1.4 4.3h4.5l-3.6 2.7 1.4 4.3L15 12.6l-3.7 2.7 1.4-4.3-3.6-2.7h4.5z" fill="#FF0"/></svg>',
    "en": '<svg class="flag" viewBox="0 0 60 30" aria-hidden="true"><rect width="60" height="30" fill="#012169"/><path d="M0 0l60 30M60 0 0 30" stroke="#fff" stroke-width="6"/><path d="M0 0l60 30M60 0 0 30" stroke="#C8102E" stroke-width="3"/><path d="M30 0v30M0 15h60" stroke="#fff" stroke-width="10"/><path d="M30 0v30M0 15h60" stroke="#C8102E" stroke-width="6"/></svg>',
    "ru": '<svg class="flag" viewBox="0 0 30 20" aria-hidden="true"><rect width="30" height="20" fill="#fff"/><rect y="6.67" width="30" height="6.67" fill="#0039A6"/><rect y="13.33" width="30" height="6.67" fill="#D52B1E"/></svg>',
}


def icon(name: str, cls: str = "ic") -> str:
    """Thẻ SVG của một icon trong bộ ICON."""
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICON[name]}</svg>'


def esc(s: str) -> str:
    """Thoát ký tự HTML cho chuỗi thường (không dùng cho chuỗi đã chứa thẻ)."""
    return html.escape(s, quote=True)


def url(lang: str, page: str = "index", anchor: str = "") -> str:
    """Đường dẫn tuyệt đối của một trang ở một ngôn ngữ, ví dụ /en/bang-gia#bang."""
    prefix = "" if lang == "vi" else "/" + lang
    path = (prefix or "/") if page == "index" else f"{prefix}/{page}"
    return path + (f"#{anchor}" if anchor else "")


class Page(MorePages):
    """Bộ dựng một trang ở một ngôn ngữ: giữ `lang`, `page` (vd. "bang-gia", "tuyen/da-lat-nha-trang"),
    `item` (dữ liệu tuyến / bài viết với trang sinh từ dữ liệu) và hàm lấy chữ `t`."""

    SITE, WA, ZALO, PHONE_TEL = SITE, WA, ZALO, PHONE_TEL

    def __init__(self, lang: str, page: str, item: dict | None = None) -> None:
        self.lang = lang
        self.page = page
        self.item = item or {}

    @staticmethod
    def icon(name: str, cls: str = "ic") -> str:
        return icon(name, cls)

    @staticmethod
    def esc(s: str) -> str:
        return esc(s)

    @staticmethod
    def url(lang: str, page: str = "index", anchor: str = "") -> str:
        return url(lang, page, anchor)

    @property
    def section(self) -> str:
        """Mục menu của trang: "tuyen/abc" thuộc "tuyen"."""
        return self.page.split("/")[0]

    def t(self, key: str) -> str:
        """Chữ của khóa `key` ở ngôn ngữ trang; thiếu bản dịch thì dùng tiếng Việt. {routes} = số tuyến."""
        row = STR[key]
        return (row[LANGS.index(self.lang)] or row[0]).replace("{routes_ru}", N_ROUTES_RU).replace("{routes}", N_ROUTES)

    def pick(self, row: tuple) -> str:
        """Lấy phần tử theo ngôn ngữ từ bộ (vi, en, ru)."""
        return (row[LANGS.index(self.lang)] or row[0]).replace("{routes_ru}", N_ROUTES_RU).replace("{routes}", N_ROUTES)

    def meta(self) -> tuple[str, str, str]:
        """(tiêu đề, mô tả, ảnh chia sẻ) của trang."""
        if self.page.startswith("tuyen/"):
            v = self.route_vars(self.item)
            return self.fmt("rt_meta_t", a=v["a"], b=v["b"], p=v["p"]), self.fmt("rt_meta_d", **v), self.item["photo"]
        if self.page.startswith("cam-nang/"):
            return self.pick(self.item["title"]) + " | " + ("Thiên Phú Travel" if self.lang == "vi" else "Thien Phu Travel"), self.pick(self.item["desc"]), self.item["img"]
        title, desc = (self.pick(x) for x in PAGE_META[self.page])
        return title, desc, "img/banner.jpg"

    # ------------------------------------------------------------ khung trang
    def head(self) -> str:
        title, desc, image = self.meta()
        canonical = SITE + (url(self.lang, self.page) if self.lang != "vi" or self.page != "index" else "/")
        alts = "".join(
            f'<link rel="alternate" hreflang="{lg}" href="{SITE}{url(lg, self.page) if (lg != "vi" or self.page != "index") else "/"}">\n'
            for lg in LANGS
        )
        x_default = SITE + (url("vi", self.page) if self.page != "index" else "/")
        return f'''<!doctype html>
<html lang="{self.lang}">
<head>
<!-- Thẻ Google (Google Ads). Mã thẻ lấy trong Google Ads > Mục tiêu > Chuyển đổi > Thiết lập thẻ Google. -->
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-PZD3P8R5"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'AW-18514642408');
</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="#0B2A5B">
<meta property="og:type" content="{"article" if self.page.startswith("cam-nang/") else "website"}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{SITE}/{image}">
<meta property="og:locale" content="{OG_LOCALE[self.lang]}">
<meta property="og:url" content="{canonical}">
<link rel="canonical" href="{canonical}">
{alts}<link rel="alternate" hreflang="x-default" href="{x_default}">
<meta name="facebook-domain-verification" content="80flu518w3gnijym9yvctttt11ngsz">
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/style.css">
{self.jsonld()}{self.jsonld_more()}</head>
<body class="page-{self.section}">
<a class="skip" href="#noi-dung">{self.t("skip")}</a>
'''

    def jsonld(self) -> str:
        """Dữ liệu có cấu trúc cho Google, chỉ gắn ở trang chủ."""
        if self.page != "index":
            return ""
        return (
            '<script type="application/ld+json">{"@context":"https://schema.org","@type":"TaxiService",'
            '"name":"Thiên Phú Travel","url":"' + SITE + url(self.lang) + '","foundingDate":"2011",'
            '"areaServed":["Ho Chi Minh City","Mui Ne","Da Lat","Nha Trang","Cam Ranh","Phu Yen","Quy Nhon","Vung Tau","Can Tho"],'
            '"telephone":"+84964559794","email":"' + EMAIL + '","sameAs":["' + FACEBOOK + '"],'
            '"openingHours":"Mo-Su 00:00-24:00","priceRange":"400.000₫ - 10.000.000₫"}</script>\n'
        )

    def lang_menu(self) -> str:
        items = "".join(
            f'<li><a href="{url(lg, self.page)}" hreflang="{lg}" lang="{lg}"'
            + (' aria-current="true"' if lg == self.lang else "")
            + f">{FLAG[lg]}{LANG_NAME[lg]}</a></li>"
            for lg in LANGS
        )
        return (
            f'<div class="lang" id="langBox"><button type="button" class="lang__btn" id="langBtn" aria-expanded="false" aria-controls="langList" aria-label="{self.t("lang_label")}">'
            f'{FLAG[self.lang]}<span>{self.lang.upper()}</span>{icon("chev", "ic ic--sm")}</button>'
            f'<ul class="lang__list" id="langList" hidden>{items}</ul></div>'
        )

    def nav_links(self) -> str:
        items = [("index", "nav_home"), ("tuyen", "nav_routes"), ("bang-gia", "nav_prices"), ("cam-nang", "nav_guides"), ("gioi-thieu", "nav_about"), ("lien-he", "nav_contact")]
        return "".join(
            f'<li><a href="{url(self.lang, p)}"' + (' aria-current="page"' if p == self.section else "") + f">{self.t(k)}</a></li>"
            for p, k in items
        )

    def book_href(self) -> str:
        return "#dat-xe" if self.page in ("index", "dat-xe") else "#dong-xe" if self.page.startswith("tuyen/") else url(self.lang, "index", "dat-xe")

    def header(self) -> str:
        return f'''<header class="hdr" id="hdr">
  <div class="wrap hdr__in">
    <a class="logo" href="{url(self.lang)}" aria-label="{self.t("logo_label")}">
      <svg class="logo__mark" viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="11" fill="#0B2A5B"/><path d="M7 23c4-9 9-13 18-13 3 0 6 1 8 2-2 5-7 9-13 9H7z" fill="#3B82F6"/><path d="M7 23h24c0 4-2 6-6 6H13c-4 0-6-2-6-6z" fill="#FFC61A"/><circle cx="13" cy="29.5" r="2.6" fill="#fff"/><circle cx="25" cy="29.5" r="2.6" fill="#fff"/></svg>
      <span class="logo__text"><b>Thiên Phú</b><small>Travel</small></span>
    </a>
    <nav class="hdr__nav" id="mainNav" aria-label="{self.t("nav_label")}"><ul>{self.nav_links()}</ul></nav>
    {self.lang_menu()}
    <a class="btn btn--sun hdr__cta" href="{self.book_href()}">{self.t("cta_book")}</a>
    <button class="hdr__toggle" id="navToggle" type="button" aria-expanded="false" aria-controls="mainNav" aria-label="{self.t("menu_open")}">{icon("menu")}</button>
  </div>
</header>
<main id="noi-dung">
'''

    def footer(self) -> str:
        year = "2026"
        return f'''
</main>
<footer class="ftr">
  <div class="wrap ftr__grid">
    <div class="ftr__brand">
      <p class="logo__text"><b>Thiên Phú</b><small>Travel</small></p>
      <p>{self.t("ftr_about")}</p>
      <a class="ftr__fb" href="{FACEBOOK}" target="_blank" rel="noopener">{icon("fb")}Facebook</a>
    </div>
    <nav aria-label="{self.t("nav_label")}"><h3>{self.t("ftr_pages")}</h3><ul>{self.nav_links()}</ul></nav>
    <div><h3>{self.t("ftr_contact")}</h3><ul class="ftr__contact">
      <li><a href="tel:{PHONE_TEL}">{icon("phone")}{PHONE_TXT}</a></li>
      <li><a href="{ZALO}" target="_blank" rel="noopener">{icon("zalo")}Zalo {PHONE_TXT}</a></li>
      <li><a href="{WA}" target="_blank" rel="noopener">{icon("wa")}WhatsApp +84 964 559 794</a></li>
      <li><a href="mailto:{EMAIL}">{icon("mail")}{EMAIL}</a></li>
    </ul></div>
  </div>
  <div class="ftr__base"><div class="wrap">© {year} Thiên Phú Travel. {self.t("ftr_rights")}</div></div>
</footer>

{self.book_modal()}
<div class="fab" aria-label="{self.t("quick_contact")}">
  <a class="fab__btn fab__btn--zalo" href="{ZALO}" target="_blank" rel="noopener" aria-label="Zalo">{icon("zalo")}</a>
  <a class="fab__btn fab__btn--wa" href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp">{icon("wa")}</a>
  <a class="fab__btn fab__btn--call" href="tel:{PHONE_TEL}" aria-label="{self.t("call")} {PHONE_TXT}">{icon("phone")}</a>
</div>
<nav class="mbar" aria-label="{self.t("quick_contact")}">
  <a class="mbar__chat" href="{self.chat_href()}" target="_blank" rel="noopener">{icon("wa" if self.lang != "vi" else "zalo")}{"WhatsApp" if self.lang != "vi" else "Zalo"}</a>
  <a class="mbar__book" href="{self.book_href()}">{icon("calendar")}{self.t("cta_book")}</a>
  <a class="mbar__call" href="tel:{PHONE_TEL}">{icon("phone")}{self.t("call")}</a>
</nav>

<script src="/js/content.js"></script>
<script src="/js/i18n.js"></script>
<script src="/js/track.js"></script>
<script src="/js/mail.js"></script>
<script src="/js/app.js"></script>
<script src="/js/booking.js"></script>
</body>
</html>
'''

    def chat_href(self) -> str:
        return ZALO if self.lang == "vi" else WA

    # ------------------------------------------------------------ khối dùng chung
    def title_raw(self, html_title: str, tag: str = "h2") -> str:
        return f'<div class="sec__head"><div><{tag} class="sec__title">{html_title}</{tag}></div></div>'

    def title(self, key: str, sub_key: str | None = None, tag: str = "h2", extra: str = "") -> str:
        sub = f'<p class="sec__sub">{self.t(sub_key)}</p>' if sub_key else ""
        return f'<div class="sec__head"><div><{tag} class="sec__title">{self.t(key)}</{tag}>{sub}</div>{extra}</div>'

    def page_hero(self, title_key: str, lede_key: str, img: str) -> str:
        return f'''
<section class="phero">
  <img class="phero__img" src="{img}" alt="" width="900" height="600" fetchpriority="high">
  <div class="wrap phero__in">
    <p class="crumb"><a href="{url(self.lang)}">{self.t("nav_home")}</a><span aria-hidden="true">/</span>{self.t("nav_" + {"bang-gia": "prices", "dat-xe": "book", "gioi-thieu": "about", "lien-he": "contact"}[self.page])}</p>
    <h1>{self.t(title_key)}</h1>
    <p class="phero__lede">{self.t(lede_key)}</p>
  </div>
</section>
'''

    def book_form(self) -> str:
        t = self.t
        pax = "".join(
            f'<option value="{n}"' + (" selected" if n == 4 else "") + f">{self.pax_label(n)}</option>" for n in range(1, 17)
        )
        bags = "".join(
            f'<option value="{n}"' + (" selected" if n == 2 else "") + f">{self.bags_label(n)}</option>" for n in range(0, 21)
        )
        return f'''
    <div class="qbook" id="dat-xe">
      <form class="qbook__form" id="bookForm" novalidate aria-label="{t("form_label")}">
        <div class="qbook__tabs" role="radiogroup" aria-label="{t("trip_label")}">
          <label><input type="radio" name="trip" value="1c" checked><span>{t("trip_1c")}</span></label>
          <label><input type="radio" name="trip" value="kh"><span>{t("trip_kh")}</span></label>
          <button type="button" class="qbook__swap" id="bSwap">{icon("swap", "ic ic--sm")}{t("swap")}</button>
        </div>
        <div class="qbook__grid">
          <div class="qf">{icon("pin")}<label for="bFrom">{t("f_from")}</label><select id="bFrom" name="from" required></select></div>
          <div class="qf">{icon("pin")}<label for="bTo">{t("f_to")}</label><select id="bTo" name="to" required></select></div>
          <p class="field__err" data-err="to"></p>
          <div class="qf">{icon("calendar")}<label for="bDate">{t("f_date")}</label><input id="bDate" name="date" type="date" required></div>
          <div class="qf">{icon("clock")}<label for="bTime">{t("f_time")}</label><input id="bTime" name="time" type="time" value="08:00"></div>
          <p class="field__err" data-err="date"></p>
          <div class="qf">{icon("users")}<label for="bPax">{t("f_pax")}</label><select id="bPax" name="pax">{pax}</select></div>
          <div class="qf">{icon("bag")}<label for="bBags">{t("f_bags")}</label><select id="bBags" name="bags">{bags}</select></div>
        </div>
        <button class="btn btn--sun btn--lg btn--block" type="submit" id="bShow">{icon("search")}{t("show_cars")}</button>
      </form>
      <ol class="qbook__steps" aria-label="{t("steps_label")}">
        <li>{icon("pin")}<b>1</b>{t("step1")}</li>
        <li>{icon("car")}<b>2</b>{t("step2")}</li>
        <li>{icon("doc")}<b>3</b>{t("step3")}</li>
      </ol>
    </div>'''

    def pax_label(self, n: int) -> str:
        if self.lang == "vi":
            return f"{n} khách"
        if self.lang == "en":
            return f"{n} passenger" + ("" if n == 1 else "s")
        return f"{n} " + ru_plural(n, "пассажир", "пассажира", "пассажиров")

    def bags_label(self, n: int) -> str:
        if n == 0:
            return self.t("bags_none")
        if self.lang == "vi":
            return f"{n} vali"
        if self.lang == "en":
            return f"{n} suitcase" + ("" if n == 1 else "s")
        return f"{n} " + ru_plural(n, "чемодан", "чемодана", "чемоданов")

    def popular(self) -> str:
        extra = f'<a class="sec__more" href="{url(self.lang, "bang-gia")}">{self.t("see_all")}{icon("arrow", "ic ic--sm")}</a>'
        return f'''
<section class="sec" id="tuyen-xe">
  <div class="wrap">
    {self.title("pop_title", "pop_sub", extra=extra)}
    <div class="routes" id="popGrid" data-mode="featured"></div>
  </div>
</section>
'''

    def cars(self, route_id: str = "") -> str:
        perks = "".join(f"<li>{icon(i)}{self.t(k)}</li>" for i, k in (("snow", "am_ac"), ("drop", "am_water"), ("spark", "am_clean"), ("wrench", "am_care")))
        return f'''
<section class="sec sec--soft" id="dong-xe">
  <div class="wrap">
    {self.title("cars_title", "cars_sub")}
    <ul class="perks">{perks}</ul>
    <p class="hint" id="carHint"{" hidden" if route_id else ""}>{self.t("cars_hint")}</p>
    <div id="carFor"></div>
    <div class="cars" id="carGrid"{f' data-route="{route_id}"' if route_id else ""}></div>
  </div>
</section>
'''

    def prices(self, with_title: bool = True) -> str:
        t = self.t
        head = self.title("price_title", "price_sub") if with_title else ""
        return f'''
<section class="sec" id="bang-gia">
  <div class="wrap">
    {head}
    <div class="ptable">
      <table>
        <caption class="sr-only">{t("price_caption")}</caption>
        <thead><tr><th scope="col">{t("th_route")}</th><th scope="col">{t("th_dist")}</th><th scope="col" class="num">{t("th_4")}</th><th scope="col" class="num">{t("th_7")}</th><th scope="col" class="num">{t("th_16")}</th><th scope="col" class="num">{t("th_9")}</th><th scope="col"><span class="sr-only">{t("th_act")}</span></th></tr></thead>
        <tbody id="priceBody"></tbody>
      </table>
    </div>
    <p class="ptable__note">{t("price_note")} <a href="tel:{PHONE_TEL}">{t("call")} {PHONE_TXT}</a></p>
  </div>
</section>
'''

    def why(self, soft: bool = False) -> str:
        cards = "".join(
            f'<li class="why__card"><span class="why__ic">{icon(ic)}</span><h3>{self.pick(title)}</h3><p>{self.pick(text)}</p></li>'
            for ic, title, text in WHY
        )
        return f'''
<section class="sec{" sec--soft" if soft else ""}" id="vi-sao">
  <div class="wrap">
    {self.title("why_title", "why_sub")}
    <ul class="why">{cards}</ul>
  </div>
</section>
'''

    def reviews(self) -> str:
        stars = "".join(icon("star") for _ in range(5))
        cards = "".join(
            f'<article class="rev"><div class="rev__stars" aria-label="5/5">{stars}</div><h3>{self.pick(q["title"])}</h3>'
            f'<p>{self.pick(q["text"])}</p><div class="rev__who"><span aria-hidden="true">{q["initial"]}</span><div><b>{self.pick(q["name"])}</b><small>{self.pick(q["where"])}</small></div></div></article>'
            for q in QUOTES
        )
        return f'''
<section class="sec sec--soft" id="danh-gia">
  <div class="wrap">
    {self.title("rev_title", "rev_sub")}
    <div class="revs">{cards}</div>
  </div>
</section>
'''

    def gallery(self) -> str:
        shots = [
            ("customers", "img/real/k-01.jpg", ("Xếp hành lý cho khách tại Nha Trang", "Loading luggage in Nha Trang", "Загрузка багажа в Нячанге")),
            ("customers", "img/real/k-04.jpg", ("Đón khách tại khách sạn Đà Lạt", "Hotel pickup in Da Lat", "Встреча у отеля в Далате")),
            ("airport", "img/real/k-13.jpg", ("Ga quốc tế Cam Ranh", "Cam Ranh international terminal", "Международный терминал Камрань")),
            ("customers", "img/real/k-10.jpg", ("Đón đoàn khách tại Phú Yên", "Group pickup in Phu Yen", "Встреча группы в Фуйене")),
            ("vehicles", "img/real/k-08.jpg", ("Xe 7 chỗ tại Nha Trang", "SUV in Nha Trang", "Внедорожник в Нячанге")),
            ("customers", "img/real/k-02.jpg", ("Khách lên xe tại Nha Trang", "Guest boarding in Nha Trang", "Посадка в Нячанге")),
            ("vehicles", "img/real/k-06.jpg", ("Xe 7 chỗ đón khách Đà Lạt", "SUV pickup in Da Lat", "Внедорожник в Далате")),
            ("customers", "img/real/k-07.jpg", ("Đón khách tại khách sạn", "Hotel pickup", "Встреча у отеля")),
            ("airport", "img/real/k-05.jpg", ("Sân bay Cam Ranh", "Cam Ranh Airport", "Аэропорт Камрань")),
            ("vehicles", "img/real/k-11.jpg", ("Cốp rộng cho hành lý", "Plenty of luggage space", "Вместительный багажник")),
            ("customers", "img/real/k-03.jpg", ("Chuyến Đà Lạt – Nha Trang", "Da Lat – Nha Trang trip", "Поездка Далат – Нячанг")),
            ("vehicles", "img/real/k-09.jpg", ("Đón khách trong phố Nha Trang", "City pickup in Nha Trang", "Подача в центре Нячанга")),
            ("places", "img/real/k-12.jpg", ("Trả khách tại Đà Lạt", "Drop-off in Da Lat", "Высадка в Далате")),
            ("vehicles", "img/p/g-interior.jpg", ("Nước suối, khăn lạnh sẵn trên xe", "Free water and cold towels on board", "Вода и холодные полотенца в салоне")),
            ("places", "img/p/g-dalat.jpg", ("Đà Lạt mùa sương", "Misty Da Lat", "Туманный Далат")),
            ("places", "img/p/g-nhatrang.jpg", ("Biển Nha Trang", "Nha Trang beach", "Пляж Нячанга")),
        ]
        chips = "".join(
            f'<button type="button" class="chip" data-filter="{k}"' + (' aria-pressed="true"' if k == "all" else ' aria-pressed="false"') + f">{self.t('gal_' + k)}</button>"
            for k in ("all", "customers", "vehicles", "airport", "places")
        )
        figs = "".join(
            f'<figure class="shot" data-cat="{cat}"><img src="/{src}" alt="{esc(self.pick(cap))}" width="900" height="600" loading="lazy"><figcaption>{esc(self.pick(cap))}</figcaption></figure>'
            for cat, src, cap in shots
        )
        return f'''
<section class="sec" id="hinh-anh">
  <div class="wrap">
    {self.title("gal_title")}
    <div class="chips" role="group" aria-label="{self.t("gal_filter")}">{chips}</div>
    <div class="shots" id="shots">{figs}</div>
  </div>
</section>
'''

    def faq(self) -> str:
        items = "".join(
            f'<details class="faq__item"><summary>{self.pick(q)}<span class="faq__plus" aria-hidden="true"></span></summary><p>{self.pick(a)}</p></details>'
            for q, a in FAQ
        )
        return f'''
<section class="sec sec--soft" id="hoi-dap">
  <div class="wrap wrap--narrow">
    {self.title("faq_title")}
    <div class="faq">{items}</div>
  </div>
</section>
'''

    def contact(self) -> str:
        t = self.t
        return f'''
<section class="sec" id="lien-he">
  <div class="wrap contact">
    <div>
      {self.title("contact_title")}
      <ul class="contact__list">
        <li><span>{icon("pin")}</span><div><b>{t("c_base")}</b></div></li>
        <li><span>{icon("phone")}</span><div><a href="tel:{PHONE_TEL}"><b>{PHONE_TXT}</b></a> · <a href="tel:{PHONE2_TEL}">{PHONE2_TXT}</a><small>{t("c_phone")}</small></div></li>
        <li><span>{icon("wa")}</span><div><a href="{WA}" target="_blank" rel="noopener"><b>+84 964 559 794</b></a><small>WhatsApp · Zalo</small></div></li>
        <li><span>{icon("mail")}</span><div><a href="mailto:{EMAIL}"><b>{EMAIL}</b></a><small>Email</small></div></li>
      </ul>
      <div class="area"><span>{icon("pin")}</span><div><b>{t("area_title")}</b><p>{t("area_text")}</p></div></div>
    </div>
    <div class="help">
      <h3>{t("help_title")}</h3>
      <p>{t("help_sub")}</p>
      <div class="help__btns">
        <a class="btn btn--wa" href="{WA}" target="_blank" rel="noopener">{icon("wa")}WhatsApp</a>
        <a class="btn btn--sun" href="{self.book_href()}">{icon("doc")}{t("cta_book")}</a>
        <a class="btn btn--blue" href="tel:{PHONE_TEL}">{icon("phone")}{t("call")}</a>
        <a class="btn btn--zalo" href="{ZALO}" target="_blank" rel="noopener">{icon("zalo")}Zalo</a>
      </div>
    </div>
  </div>
</section>
'''

    # ------------------------------------------------------------ các trang
    def page_index(self) -> str:
        t = self.t
        perks = "".join(
            f"<li><span>{icon(i)}</span>{t(k)}</li>" for i, k in (("pin", "perk_door"), ("user", "perk_private"), ("shield", "perk_safe"), ("tag", "perk_price"))
        )
        hero = f'''
<section class="hero">
  <div class="hero__banner">
    <img class="hero__img" src="/img/banner.jpg" alt="" width="1200" height="545" fetchpriority="high">
    <div class="wrap hero__copy">
      <h1 class="hero__title">{t("hero_title")}</h1>
      <p class="hero__routes">{t("hero_routes")}</p>
      <ul class="hero__perks">{perks}</ul>
    </div>
  </div>
  <div class="wrap">{self.book_form()}
  </div>
</section>
'''
        return (hero + self.popular() + self.cars() + self.prices() + self.why() + self.reviews() + self.gallery() + self.faq()
                + self.explore(soft=True) + self.guides_teaser() + self.contact())

    def page_bang_gia(self) -> str:
        t = self.t
        incl_yes = "".join(f"<li>{icon('check')}{self.pick(x)}</li>" for x in INCL["yes"])
        incl_no = "".join(f"<li>{icon('x')}{self.pick(x)}</li>" for x in INCL["no"])
        return self.page_hero("bg_title", "bg_lede", "/img/p/hcm-dalat.jpg") + self.prices(with_title=False) + f'''
<section class="sec sec--soft" id="tat-ca-tuyen">
  <div class="wrap">
    {self.title("all_title", "all_sub")}
    <div class="routes" id="allGrid" data-mode="all"></div>
  </div>
</section>
<section class="sec" id="gia-gom">
  <div class="wrap">
    {self.title("incl_title")}
    <div class="incl">
      <div class="incl__box incl__box--yes"><h3>{t("incl_yes")}</h3><ul>{incl_yes}</ul></div>
      <div class="incl__box incl__box--no"><h3>{t("incl_no")}</h3><ul>{incl_no}</ul></div>
    </div>
  </div>
</section>
''' + self.cars() + self.contact()

    def page_dat_xe(self) -> str:
        return self.page_hero("dx_title", "dx_lede", "/img/p/g-airport.jpg") + f'''
<section class="sec sec--form">
  <div class="wrap">{self.book_form()}
  </div>
</section>
''' + self.cars() + self.why() + self.faq() + self.contact()

    def page_gioi_thieu(self) -> str:
        values = "".join(
            f"<li><b>{self.pick(title)}</b><p>{self.pick(text)}</p></li>" for title, text in VALUES
        )
        return self.page_hero("gt_title", "gt_lede", "/img/p/g-fleet.jpg") + f'''
<section class="sec">
  <div class="wrap about">
    <div class="about__copy">
      {self.title("gt_story_title")}
      <p>{self.t("gt_story_1")}</p>
      <p>{self.t("gt_story_2")}</p>
      <ul class="stats">
        <li><b>15+</b><span>{self.t("stat_years")}</span></li>
        <li><b>{N_ROUTES}</b><span>{self.t("stat_routes")}</span></li>
        <li><b>4</b><span>{self.t("stat_cars")}</span></li>
        <li><b>24/7</b><span>{self.t("stat_support")}</span></li>
      </ul>
    </div>
    <img class="about__img" src="/img/p/g-interior.jpg" alt="{esc(self.t("gt_img_alt"))}" width="900" height="600" loading="lazy">
  </div>
</section>
<section class="sec sec--soft">
  <div class="wrap">
    {self.title("values_title", "values_sub")}
    <ol class="values">{values}</ol>
  </div>
</section>
''' + self.why() + self.gallery() + self.contact()

    def page_lien_he(self) -> str:
        services = "".join(
            f'<li class="why__card why__card--left"><span class="why__ic">{icon(ic)}</span><h3>{self.pick(title)}</h3><p>{self.pick(text)}</p></li>'
            for ic, title, text in SERVICES
        )
        return self.page_hero("lh_title", "lh_lede", "/img/p/sbcr-nhatrang.jpg") + self.contact() + f'''
<section class="sec sec--soft" id="dich-vu">
  <div class="wrap">
    {self.title("sv_title", "sv_sub")}
    <ul class="why">{services}</ul>
  </div>
</section>
''' + self.faq()

    def render(self) -> str:
        if self.page.startswith("tuyen/"):
            body = self.page_route()
        elif self.page.startswith("cam-nang/"):
            body = self.page_guide()
        else:
            body = getattr(self, "page_" + self.page.replace("-", "_"))()
        return self.head() + self.header() + body + self.footer()


def out_path(lang: str, page: str) -> pathlib.Path:
    """Tệp ra: /tuyen → tuyen/index.html (Vercel phục vụ /tuyen), /tuyen/abc → tuyen/abc.html."""
    folder = ROOT if lang == "vi" else ROOT / lang
    target = folder / page / "index.html" if page in ("tuyen", "cam-nang") else folder / f"{page}.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    return target


def all_pages() -> list[tuple[str, dict | None]]:
    return [(p, None) for p in PAGES] + list(dynamic_pages())


def sitemap() -> str:
    rows = []
    for page, _ in all_pages():
        for lang in LANGS:
            loc = SITE + (url(lang, page) if lang != "vi" or page != "index" else "/")
            alts = "".join(
                f'<xhtml:link rel="alternate" hreflang="{lg}" href="{SITE}{url(lg, page) if lg != "vi" or page != "index" else "/"}"/>'
                for lg in LANGS
            )
            rows.append(f"  <url><loc>{loc}</loc>{alts}</url>")
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(rows)
        + "\n</urlset>\n"
    )


def main() -> None:
    pages = all_pages()
    for lang in LANGS:
        for page, item in pages:
            out_path(lang, page).write_text(Page(lang, page, item).render(), encoding="utf-8")
    (ROOT / "sitemap.xml").write_text(sitemap(), encoding="utf-8")
    print(f"Đã dựng {len(LANGS) * len(pages)} trang và sitemap.xml")


if __name__ == "__main__":
    main()
