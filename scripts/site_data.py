"""Dữ liệu dùng chung lúc dựng trang: đọc js/content.js (tuyến, giá, xe, tên địa điểm)
qua Node để trang tĩnh và JS dùng chung một nguồn, cùng các hàm định dạng theo ngôn ngữ."""
from __future__ import annotations

import json
import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
LANGS = ("vi", "en", "ru")
NBSP = " "


def load_content() -> dict:
    """Chạy content.js trong Node và trả về window.TP_CONTENT dạng dict."""
    script = "global.window={};require(process.argv[1]);process.stdout.write(JSON.stringify(window.TP_CONTENT))"
    out = subprocess.run(
        ["node", "-e", script, str(ROOT / "js" / "content.js")], check=True, capture_output=True, text=True
    ).stdout
    return json.loads(out)


CONTENT = load_content()
ROUTES: list[dict] = CONTENT["routes"]
CARS: list[dict] = CONTENT["cars"]
PLACES: dict[str, list[str]] = CONTENT["places"]
USD_RATE: int = CONTENT["brand"].get("usdRate", 0)
ROUTE_BY_ID = {r["id"]: r for r in ROUTES}


def place(name: str, lang: str, short: bool = False) -> str:
    """Tên địa điểm theo ngôn ngữ, giống TP_I18N.place."""
    row = PLACES.get(name)
    if not row:
        return name
    if lang == "vi":
        return row[1] if short else row[0]
    return row[2] if lang == "en" else row[3]


def money(n: int, lang: str) -> str:
    """1.400.000đ (vi), 1,400,000 VND (en), 1 400 000 ₫ (ru)."""
    if lang == "en":
        return f"{n:,} VND"
    if lang == "ru":
        return f"{n:,}".replace(",", NBSP) + NBSP + "₫"
    return f"{n:,}".replace(",", ".") + "đ"


def usd(n: int, lang: str) -> str:
    """Giá đô tham khảo, chỉ cho trang Anh/Nga."""
    if lang == "vi" or not USD_RATE or not n:
        return ""
    return f"(~ {round(n / USD_RATE)} USD)"


def duration(s: str, lang: str) -> str:
    """"≈ 3,5 giờ" → "≈ 3.5 h" / "≈ 3,5 ч"."""
    if lang == "vi":
        return s
    out = s.replace("giờ", "h" if lang == "en" else "ч").replace("phút", "min" if lang == "en" else "мин")
    return out.replace(",", ".") if lang == "en" else out


def km(s: str, lang: str) -> str:
    out = s.replace("-", "–")
    return out.replace("km", "км") if lang == "ru" else out


def ru_plural(n: int, one: str, few: str, many: str) -> str:
    """Số nhiều tiếng Nga: 1 пассажир, 2 пассажира, 5 пассажиров, 21 пассажир."""
    if n % 10 == 1 and n % 100 != 11:
        return one
    if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14:
        return few
    return many


def related_routes(route: dict, limit: int = 6) -> list[dict]:
    """Tuyến khác có chung điểm đầu hoặc điểm cuối, gần nhất trước."""
    ends = {route["from"], route["to"]}
    same = [r for r in ROUTES if r is not route and ({r["from"], r["to"]} & ends)]
    return same[:limit]


def groups() -> list[tuple[str, list[dict]]]:
    """Gom tuyến theo điểm xuất phát (thứ tự xuất hiện) cho mục "Khám phá các tuyến"."""
    out: dict[str, list[dict]] = {}
    for r in ROUTES:
        out.setdefault(r["from"], []).append(r)
    return list(out.items())


# Mã quốc gia cho ô điện thoại (giống web mẫu): (mã ISO hiển thị, mã gọi).
COUNTRY_CODES = (
    ("VN", "+84"), ("RU/KZ", "+7"), ("US/CA", "+1"), ("UK", "+44"), ("AU", "+61"), ("NZ", "+64"),
    ("KR", "+82"), ("JP", "+81"), ("CN", "+86"), ("TW", "+886"), ("HK", "+852"), ("SG", "+65"),
    ("MY", "+60"), ("TH", "+66"), ("KH", "+855"), ("LA", "+856"), ("ID", "+62"), ("PH", "+63"),
    ("IN", "+91"), ("DE", "+49"), ("FR", "+33"), ("NL", "+31"), ("BE", "+32"), ("CH", "+41"),
    ("AT", "+43"), ("IT", "+39"), ("ES", "+34"), ("PT", "+351"), ("IE", "+353"), ("SE", "+46"),
    ("NO", "+47"), ("DK", "+45"), ("FI", "+358"), ("PL", "+48"), ("CZ", "+420"), ("UA", "+380"),
    ("BY", "+375"), ("UZ", "+998"), ("KG", "+996"), ("GE", "+995"), ("AM", "+374"), ("AZ", "+994"),
    ("LT", "+370"), ("LV", "+371"), ("EE", "+372"), ("TR", "+90"), ("IL", "+972"), ("AE", "+971"),
    ("SA", "+966"), ("QA", "+974"), ("EG", "+20"), ("ZA", "+27"), ("BR", "+55"), ("MX", "+52"),
)
