#!/usr/bin/env python3
"""Ảnh sạch (không chữ) cho giao diện mới 12/2026: thẻ tuyến, thẻ xe, thư viện ảnh.
Cắt vùng không dính chữ từ poster gốc, dùng chung cho cả 3 ngôn ngữ.
Ảnh gốc: xem hướng dẫn ở tuyen-moi.py, thêm `cp img/car-*.jpg SRC/`.
Chạy: python3 scripts/tao-anh/anh-sach.py SRC img"""
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from importlib import import_module

ROUTE_JOBS = import_module("tuyen-moi").JOBS

# tên ảnh ra: (ảnh nguồn, vùng cắt, cỡ ra)
EXTRA = {
    "c-4": ("car-4", (0, 440, 1200, 1160), (800, 480)),
    "c-7": ("car-7", (0, 380, 1200, 1000), (800, 480)),
    "c-16": ("car-16", (0, 370, 1200, 1060), (800, 480)),
    "g-interior": ("gal-interior", (0, 185, 1200, 595), (900, 600)),
    "g-airport": ("gal-airport", (60, 255, 900, 590), (900, 600)),
    "g-fleet": ("gal-fleet", (0, 540, 1200, 1005), (900, 600)),
    "g-dalat": ("gal-dalat-road", (0, 380, 1200, 945), (900, 600)),
    "g-nhatrang": ("gal-nhatrang", (0, 335, 1200, 880), (900, 600)),
}


def cover(im: Image.Image, size: tuple[int, int]) -> Image.Image:
    """Cắt giữa cho đúng tỉ lệ rồi thu về `size`."""
    tw, th = size
    w, h = im.size
    if w / h > tw / th:
        nw = int(h * tw / th)
        im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else:
        nh = int(w * th / tw)
        im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    return im.resize(size, Image.LANCZOS)


def save(im: Image.Image, path: str) -> None:
    im.convert("RGB").save(path, quality=80, optimize=True, progressive=True)


def main(src_dir: str, img_dir: str) -> None:
    os.makedirs(os.path.join(img_dir, "p"), exist_ok=True)
    for name, (src, box, _title, _sub) in ROUTE_JOBS.items():
        x0, y0, x1, y1 = box
        im = Image.open(os.path.join(src_dir, src + ".jpg")).crop((x0, y0, x1, y1 - 40))  # bỏ mép dải chữ
        save(cover(im, (800, 600)), os.path.join(img_dir, "p", name[2:] + ".jpg"))
    for name, (src, box, size) in EXTRA.items():
        im = Image.open(os.path.join(src_dir, src + ".jpg")).crop(box)
        save(cover(im, size), os.path.join(img_dir, "p", name + ".jpg"))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
