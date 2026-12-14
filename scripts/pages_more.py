"""Phần dựng trang thêm cho build.py (giống web mẫu):
cửa sổ "Hoàn tất đặt xe", mục "Khám phá các tuyến", cẩm nang, trang riêng từng tuyến
(/tuyen/<slug>) và từng bài viết (/cam-nang/<slug>).

`MorePages` là lớp trộn vào `build.Page`; dùng self.t, self.pick, self.icon, self.esc,
self.url và các hằng liên hệ do Page cung cấp."""
from __future__ import annotations

import json

from guide_text import GUIDES
from i18n_text import INCL
from route_text import ROUTE_TEXT
from site_data import (
    CARS, COUNTRY_CODES, ROUTE_BY_ID, ROUTES, duration, groups, km, money, place, related_routes,
)

GUIDE_BY_SLUG = {g["slug"]: g for g in GUIDES}


class MorePages:
    """Các khối và trang mới; trộn vào Page."""

    # ------------------------------------------------------------ tiện ích
    def place(self, name: str, short: bool = False) -> str:
        return place(name, self.lang, short)

    def money(self, n: int) -> str:
        return money(n, self.lang)

    def route_name(self, r: dict, short: bool = True) -> str:
        return f"{self.place(r['from'], short)} – {self.place(r['to'], short)}"

    def fmt(self, key: str, **kw: str) -> str:
        s = self.t(key)
        for k, v in kw.items():
            s = s.replace("{" + k + "}", v)
        return s

    def route_vars(self, r: dict) -> dict:
        p = r["price"]
        return {
            "a": self.place(r["from"], True), "b": self.place(r["to"], True),
            "km": km(r["km"], self.lang), "h": duration(r["hours"], self.lang), "p": self.money(p["4"]),
            "p4": self.money(p["4"]), "p7": self.money(p["7"]),
            "p16": self.money(p["16"]) if "16" in p else self.t("rt_ask"),
            "p9": self.money(p["9"]) if "9" in p else self.t("rt_ask"),
        }

    def crumb(self, items: list[tuple[str, str | None]]) -> str:
        parts = [f'<a href="{href}">{self.esc(label)}</a>' if href else self.esc(label) for label, href in items]
        return '<p class="crumb">' + '<span aria-hidden="true">/</span>'.join(parts) + "</p>"

    def hero_block(self, img: str, crumbs: list[tuple[str, str | None]], h1: str, lede: str, extra: str = "") -> str:
        return f'''
<section class="phero">
  <img class="phero__img" src="/{img}" alt="" width="900" height="600" fetchpriority="high">
  <div class="wrap phero__in">
    {self.crumb(crumbs)}
    <h1>{h1}</h1>
    <p class="phero__lede">{lede}</p>{extra}
  </div>
</section>
'''

    # ------------------------------------------------------------ cửa sổ đặt xe
    def book_modal(self) -> str:
        t, ic = self.t, self.icon
        default_cc = "+7" if self.lang == "ru" else "+84"
        cc = "".join(
            f'<option value="{code}"' + (" selected" if code == default_cc else "") + f">{iso} {code}</option>"
            for iso, code in COUNTRY_CODES
        )
        bags = "".join(
            f'<option value="{n}"' + (" selected" if n == 2 else "") + f">{self.bags_label(n)}</option>" for n in range(0, 21)
        )
        vias = (("whatsapp", "wa", "WhatsApp"), ("zalo", "zalo", "Zalo"), ("phone", "phone", t("via_phone")), ("email", "mail", "Email"))
        first_via = "zalo" if self.lang == "vi" else "whatsapp"
        via = "".join(
            f'<label class="bm__via"><input type="radio" name="via" value="{v}"' + (" checked" if v == first_via else "") + f'><span>{ic(i)}{label}</span></label>'
            for v, i, label in (sorted(vias, key=lambda x: x[0] != "zalo") if self.lang == "vi" else vias)
        )
        email_req = "" if self.lang == "vi" else " required"
        star = '<i aria-hidden="true">*</i>'
        return f'''
<dialog class="bm" id="bm" aria-labelledby="bmTitle">
  <form class="bm__form" id="bmForm" novalidate>
    <div class="bm__head"><h2 id="bmTitle">{t("bm_title")}</h2><button type="button" class="bm__x" id="bmClose" aria-label="{t("bm_close")}">{ic("x")}</button></div>
    <div class="bm__sum">
      <img id="bmImg" src="/img/p/c-4.jpg" alt="" width="120" height="80">
      <div><p class="bm__route" id="bmRoute"></p><p class="bm__car" id="bmCar"></p>
        <p class="bm__price"><b id="bmPrice"></b> <small id="bmUsd"></small></p>
        <button type="button" class="bm__change" id="bmChange">{t("bm_change")}</button></div>
    </div>
    <div class="bm__done" id="bmDone" tabindex="-1" hidden>
      <span class="bm__ok">{ic("check")}</span>
      <h3>{t("ok_title")}</h3>
      <p id="bmDoneText"></p>
      <p class="bm__faster">{t("ok_faster")}</p>
      <div class="bm__btns">
        <a class="btn btn--wa" id="bmDoneWa" href="{self.WA}" target="_blank" rel="noopener">{ic("wa")}WhatsApp</a>
        <a class="btn btn--zalo" href="{self.ZALO}" target="_blank" rel="noopener">{ic("zalo")}Zalo</a>
        <a class="btn btn--blue" href="tel:{self.PHONE_TEL}">{ic("phone")}{t("call")}</a>
      </div>
      <button type="button" class="btn btn--sun btn--block" id="bmDoneClose">{t("ok_close")}</button>
    </div>
    <div class="bm__body" id="bmBody">
      <h3 class="bm__step"><b>1</b>{t("bm_s1")}</h3>
      <div class="bm__grid">
        <div class="bm__f bm__f--full"><span class="bm__lab">{t("bm_trip")}</span>
          <div class="bm__seg" role="radiogroup" aria-label="{t("bm_trip")}">
            <label><input type="radio" name="trip" value="1c" checked><span>{t("trip_1c")}</span></label>
            <label><input type="radio" name="trip" value="kh"><span>{t("trip_kh")}</span></label>
          </div></div>
        <div class="bm__grid bm__f--full" id="bmRouteBox">
          <div class="bm__f"><label for="bmFrom">{t("f_from")} {star}</label><select id="bmFrom" name="from"></select></div>
          <div class="bm__f"><label for="bmTo">{t("f_to")} {star}</label><select id="bmTo" name="to"></select><p class="field__err" data-err="to"></p></div>
        </div>
        <div class="bm__f"><label for="bmDate">{t("f_date")} {star}</label><input id="bmDate" name="date" type="date" required><p class="field__err" data-err="date"></p></div>
        <div class="bm__f"><label for="bmTime">{t("f_time")} {star}</label><input id="bmTime" name="time" type="time" value="08:00" required><p class="field__err" data-err="time"></p></div>
        <div class="bm__grid bm__f--full" id="bmReturn" hidden>
          <div class="bm__f"><label for="bmRDate">{t("f_rdate")}</label><input id="bmRDate" name="rdate" type="date"><p class="field__err" data-err="rdate"></p></div>
          <div class="bm__f"><label for="bmRTime">{t("f_rtime")}</label><input id="bmRTime" name="rtime" type="time"></div>
        </div>
        <div class="bm__f bm__f--full"><label for="bmPick">{t("f_pick")} {star}</label><input id="bmPick" name="pick" type="text" required autocomplete="street-address"><p class="field__err" data-err="pick"></p></div>
        <div class="bm__f bm__f--full"><label for="bmDrop">{t("f_drop")} {star}</label><input id="bmDrop" name="drop" type="text" required><p class="field__err" data-err="drop"></p></div>
        <div class="bm__f bm__f--full"><label for="bmFlight">{t("f_flight")}</label><input id="bmFlight" name="flight" type="text" placeholder="VN123" autocomplete="off"></div>
        <div class="bm__f"><label for="bmPax">{t("f_pax")} {star}</label><select id="bmPax" name="pax"></select></div>
        <div class="bm__f"><label for="bmBags">{t("f_bags")}</label><select id="bmBags" name="bags">{bags}</select></div>
      </div>
      <h3 class="bm__step"><b>2</b>{t("bm_s2")}</h3>
      <div class="bm__grid">
        <div class="bm__f bm__f--full"><label for="bmName">{t("f_fullname")} {star}</label><input id="bmName" name="name" type="text" autocomplete="name" placeholder="{t("ph_name")}" required><p class="field__err" data-err="name"></p></div>
        <div class="bm__f bm__f--full"><label for="bmPhone">{t("f_phone2")} {star}</label>
          <div class="bm__tel"><select name="cc" aria-label="{t("f_cc")}">{cc}</select><input id="bmPhone" name="phone" type="tel" inputmode="tel" autocomplete="tel-national" placeholder="{t("ph_phone2")}" required></div>
          <p class="field__err" data-err="phone"></p></div>
        <div class="bm__f bm__f--full"><label for="bmEmail">{t("f_email")}{"" if self.lang == "vi" else " " + star}</label><input id="bmEmail" name="email" type="email" autocomplete="email" placeholder="name@gmail.com"{email_req}><p class="field__err" data-err="email"></p></div>
      </div>
      <h3 class="bm__step"><b>3</b>{t("bm_s3")}</h3>
      <div class="bm__vias" role="radiogroup" aria-label="{t("bm_s3")}">{via}</div>
      <h3 class="bm__step"><b>4</b>{t("bm_s4")}</h3>
      <textarea class="bm__note" name="note" rows="3" aria-label="{t("bm_s4")}" placeholder="{t("ph_req")}"></textarea>
      <label class="bm__trap" aria-hidden="true">{t("bm_trap")}<input type="text" name="website" tabindex="-1" autocomplete="off"></label>
      <button class="btn btn--sun btn--lg btn--block" type="submit" id="bmSend">{t("bm_send")}{ic("arrow", "ic ic--sm")}</button>
      <p class="bm__privacy">{t("privacy")}</p>
    </div>
  </form>
</dialog>
'''

    # ------------------------------------------------------------ khám phá tuyến, cẩm nang
    def explore(self, soft: bool = False) -> str:
        cols = "".join(
            f'<div class="explore__col"><h3>{self.icon("pin")}{self.esc(self.place(origin, True))}</h3><ul>'
            + "".join(
                f'<li><a href="{self.url(self.lang, "tuyen/" + r["slug"])}"><span>{self.esc(self.place(r["to"], True))}</span>'
                f'<small>{self.t_from()} {self.money(r["price"]["4"])}</small></a></li>'
                for r in rs
            )
            + "</ul></div>"
            for origin, rs in groups()
        )
        return f'''
<section class="sec{" sec--soft" if soft else ""}" id="kham-pha">
  <div class="wrap">
    {self.title("ex_title", "ex_sub")}
    <div class="explore">{cols}</div>
  </div>
</section>
'''

    def t_from(self) -> str:
        return {"vi": "từ", "en": "from", "ru": "от"}[self.lang]

    def guide_card(self, g: dict) -> str:
        href = self.url(self.lang, "cam-nang/" + g["slug"])
        return (
            f'<article class="gcard"><a class="gcard__img" href="{href}" tabindex="-1" aria-hidden="true"><img src="/{g["img"]}" alt="" width="800" height="600" loading="lazy"></a>'
            f'<div class="gcard__body"><p class="gcard__meta">{self.icon("clock", "ic ic--sm")}{self.fmt("gd_min", n=str(g["minutes"]))}</p>'
            f'<h3><a href="{href}">{self.esc(self.pick(g["title"]))}</a></h3><p>{self.esc(self.pick(g["desc"]))}</p>'
            f'<a class="gcard__more" href="{href}">{self.t("gd_more")}{self.icon("arrow", "ic ic--sm")}</a></div></article>'
        )

    def guides_teaser(self, exclude: str = "", title_key: str = "gd_title", soft: bool = False) -> str:
        items = [g for g in GUIDES if g["slug"] != exclude][:3]
        extra = f'<a class="sec__more" href="{self.url(self.lang, "cam-nang")}">{self.t("gd_all")}{self.icon("arrow", "ic ic--sm")}</a>'
        return f'''
<section class="sec{" sec--soft" if soft else ""}" id="cam-nang">
  <div class="wrap">
    {self.title(title_key, "gd_sub" if title_key == "gd_title" else None, extra=extra)}
    <div class="gcards">{"".join(self.guide_card(g) for g in items)}</div>
  </div>
</section>
'''

    # ------------------------------------------------------------ trang danh sách
    def page_tuyen(self) -> str:
        crumbs = [(self.t("nav_home"), self.url(self.lang)), (self.t("nav_routes"), None)]
        return self.hero_block("img/p/hcm-dalat.jpg", crumbs, self.t("tx_title"), self.t("tx_lede")) + self.explore() + f'''
<section class="sec sec--soft" id="tat-ca-tuyen">
  <div class="wrap">
    {self.title("all_title", "all_sub")}
    <div class="routes" data-mode="all"></div>
  </div>
</section>
''' + self.contact()

    def page_cam_nang(self) -> str:
        crumbs = [(self.t("nav_home"), self.url(self.lang)), (self.t("nav_guides"), None)]
        return self.hero_block("img/p/g-dalat.jpg", crumbs, self.t("gd_title"), self.t("gd_lede")) + f'''
<section class="sec">
  <div class="wrap"><div class="gcards">{"".join(self.guide_card(g) for g in GUIDES)}</div></div>
</section>
''' + self.explore(soft=True) + self.contact()

    # ------------------------------------------------------------ trang riêng một tuyến
    def page_route(self) -> str:
        r = self.item
        v = self.route_vars(r)
        txt = ROUTE_TEXT[r["id"]]
        facts = "".join(
            f'<li>{self.icon(i)}<span><small>{self.t(lab)}</small><b>{val}</b></span></li>'
            for i, lab, val in (
                ("pin", "rt_dist", v["km"]), ("clock", "rt_dur", v["h"]), ("tag", "rt_from", v["p"]), ("car", "rt_door", self.t("rt_door_s")),
            )
        )
        crumbs = [(self.t("nav_home"), self.url(self.lang)), (self.t("nav_routes"), self.url(self.lang, "tuyen")), (self.route_name(r), None)]
        hero = self.hero_block(
            r["photo"], crumbs, self.esc(self.fmt("rt_h1", a=v["a"], b=v["b"])), self.esc(self.fmt("rt_lede", p=v["p"])),
            extra=f'\n    <ul class="rfacts">{facts}</ul>',
        )
        stops = "".join(f"<li>{self.icon('pin')}<span>{self.esc(self.pick(s))}</span></li>" for s in txt["stops"])
        incl = "".join(f"<li>{self.icon('check')}{self.pick(x)}</li>" for x in INCL["yes"])
        about = f'''
<section class="sec" id="ve-tuyen">
  <div class="wrap rabout">
    <div>
      {self.title_raw(self.fmt("rt_about", a=self.esc(v["a"]), b=self.esc(v["b"])))}
      <p class="rabout__intro">{self.esc(self.pick(txt["intro"]))}</p>
      <div class="rabout__tip">{self.icon("spark")}<div><b>{self.t("rt_tip")}</b><p>{self.esc(self.pick(txt["tip"]))}</p></div></div>
    </div>
    <div class="rabout__side">
      <h3>{self.t("rt_stops")}</h3><ul class="rabout__stops">{stops}</ul>
      <h3>{self.t("incl_yes")}</h3><ul class="rabout__incl">{incl}</ul>
    </div>
  </div>
</section>
'''
        faq = "".join(
            f'<details class="faq__item"><summary>{self.esc(q)}<span class="faq__plus" aria-hidden="true"></span></summary><p>{self.esc(a)}</p></details>'
            for q, a in self.route_faq(r)
        )
        related = ",".join(x["id"] for x in related_routes(r, 4))
        return hero + self.cars(route_id=r["id"]) + about + f'''
<section class="sec sec--soft" id="hoi-dap">
  <div class="wrap wrap--narrow">
    {self.title("rt_faq")}
    <div class="faq">{faq}</div>
  </div>
</section>
<section class="sec" id="tuyen-lien-quan">
  <div class="wrap">
    {self.title("rt_other", extra=f'<a class="sec__more" href="{self.url(self.lang, "tuyen")}">{self.t("see_all")}{self.icon("arrow", "ic ic--sm")}</a>')}
    <div class="routes" data-mode="ids" data-ids="{related}"></div>
  </div>
</section>
''' + self.guides_teaser(soft=True) + self.contact()

    def route_faq(self, r: dict) -> list[tuple[str, str]]:
        v = self.route_vars(r)
        out = []
        for n in range(1, 5):
            q, a = self.t(f"rt_q{n}"), self.t(f"rt_a{n}")
            for k, val in v.items():
                q, a = q.replace("{" + k + "}", val), a.replace("{" + k + "}", val)
            out.append((q, a))
        return out

    # ------------------------------------------------------------ trang một bài cẩm nang
    def page_guide(self) -> str:
        g = self.item
        crumbs = [(self.t("nav_home"), self.url(self.lang)), (self.t("nav_guides"), self.url(self.lang, "cam-nang")), (self.pick(g["title"]), None)]
        meta = f'\n    <p class="phero__meta">{self.icon("clock", "ic ic--sm")}{self.fmt("gd_min", n=str(g["minutes"]))} · {g["date"][8:10]}/{g["date"][5:7]}/{g["date"][:4]}</p>'
        hero = self.hero_block(g["img"], crumbs, self.esc(self.pick(g["title"])), self.esc(self.pick(g["desc"])), extra=meta)
        side = "".join(
            f'<li><a href="{self.url(self.lang, "tuyen/" + r["slug"])}"><b>{self.esc(self.route_name(r))}</b>'
            f'<small>{self.t_from()} {self.money(r["price"]["4"])} · {duration(r["hours"], self.lang)}</small>{self.icon("arrow", "ic ic--sm")}</a></li>'
            for r in (ROUTE_BY_ID[i] for i in g["routes"] if i in ROUTE_BY_ID)
        )
        return hero + f'''
<section class="sec">
  <div class="wrap guide">
    <article class="prose">{self.pick(g["body"])}</article>
    <aside class="guide__side">
      <div class="guide__box">
        <h2>{self.t("gd_book")}</h2>
        <ul class="guide__routes">{side}</ul>
        <div class="guide__btns">
          <a class="btn btn--{"zalo" if self.lang == "vi" else "wa"}" href="{self.chat_href()}" target="_blank" rel="noopener">{self.icon("zalo" if self.lang == "vi" else "wa")}{"Zalo" if self.lang == "vi" else "WhatsApp"}</a>
          <a class="btn btn--blue" href="tel:{self.PHONE_TEL}">{self.icon("phone")}{self.t("call")}</a>
        </div>
      </div>
    </aside>
  </div>
</section>
''' + self.guides_teaser(exclude=g["slug"], title_key="gd_other", soft=True) + self.contact()

    # ------------------------------------------------------------ dữ liệu có cấu trúc
    def jsonld_more(self) -> str:
        site = self.SITE
        page = self.page
        if not page.startswith(("tuyen/", "cam-nang/")):
            return ""
        home = (self.t("nav_home"), site + self.url(self.lang))
        if page.startswith("tuyen/"):
            r = self.item
            trail = [home, (self.t("nav_routes"), site + self.url(self.lang, "tuyen")), (self.route_name(r), site + self.url(self.lang, page))]
            faq = {
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in self.route_faq(r)
                ],
            }
            extra = [faq]
        else:
            g = self.item
            trail = [home, (self.t("nav_guides"), site + self.url(self.lang, "cam-nang")), (self.pick(g["title"]), site + self.url(self.lang, page))]
            extra = [{
                "@type": "Article", "headline": self.pick(g["title"]), "description": self.pick(g["desc"]),
                "image": site + "/" + g["img"], "datePublished": g["date"], "inLanguage": self.lang,
                "author": {"@type": "Organization", "name": "Thien Phu Travel"},
            }]
        crumbs = {
            "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(trail)],
        }
        data = {"@context": "https://schema.org", "@graph": [crumbs] + extra}
        return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + "</script>\n"


def dynamic_pages() -> list[tuple[str, dict]]:
    """Các trang sinh từ dữ liệu: (đường dẫn trang, dữ liệu)."""
    return [("tuyen/" + r["slug"], r) for r in ROUTES] + [("cam-nang/" + g["slug"], g) for g in GUIDES]


__all__ = ["MorePages", "dynamic_pages", "CARS", "ROUTES"]
