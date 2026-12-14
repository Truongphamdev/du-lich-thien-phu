#!/usr/bin/env python3
"""Ảnh tạm cho xe Limousine 9 chỗ (chưa có ảnh thật): nền trời, mặt đường, dáng xe van.
Có ảnh thật thì thay img/p/c-9.jpg (800x480) và bỏ file này.
Chạy: python3 scripts/tao-anh/limo-tam.py img/p/c-9.jpg"""
import sys

from PIL import Image, ImageDraw, ImageFilter

W, H = 1600, 960


def main(out: str) -> None:
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    for y in range(H):  # trời xanh nhạt dần xuống
        k = y / H
        d.line([(0, y), (W, y)], fill=(int(120 + 110 * k), int(175 + 60 * k), int(235 + 15 * k)))
    d.polygon([(0, 700), (W, 640), (W, H), (0, H)], fill=(70, 78, 92))  # mặt đường
    d.line([(0, 820), (W, 770)], fill=(240, 240, 240), width=8)
    # thân xe van dài
    body = [(250, 640), (250, 400), (330, 330), (1120, 320), (1280, 420), (1350, 520), (1360, 640)]
    shadow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(shadow).ellipse([230, 610, 1390, 700], fill=140)
    im.paste((30, 30, 40), mask=shadow.filter(ImageFilter.GaussianBlur(18)))
    d.polygon(body, fill=(22, 30, 46))
    d.line([(260, 560), (1355, 560)], fill=(200, 160, 60), width=6)  # viền vàng
    for x0 in (370, 560, 750, 940):  # cửa sổ hành khách
        d.rounded_rectangle([x0, 370, x0 + 160, 470], 18, fill=(70, 95, 130))
    d.polygon([(1130, 360), (1250, 450), (1130, 470)], fill=(90, 120, 160))  # kính lái
    for cx in (440, 1150):  # bánh xe
        d.ellipse([cx - 80, 560, cx + 80, 720], fill=(15, 15, 18))
        d.ellipse([cx - 40, 600, cx + 40, 680], fill=(160, 165, 175))
    d.rectangle([1300, 520, 1356, 545], fill=(255, 220, 120))  # đèn trước
    im.resize((800, 480), Image.LANCZOS).save(out, quality=82, optimize=True)


if __name__ == "__main__":
    main(sys.argv[1])
