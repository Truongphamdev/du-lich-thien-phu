#!/usr/bin/env python3
"""Ảnh thật khách gửi (12/2026): cắt bỏ dải chữ Timemark (giờ, địa chỉ, số điện thoại),
chỉ giữ phần hình, thu nhỏ cho web.
Chạy: python3 scripts/tao-anh/anh-that.py ~/Downloads/anhxe img/real"""
import os
import sys

from PIL import Image, ImageOps

# tên ra: (đầu tên file gốc, vùng cắt không dính chữ)
JOBS = {
    "k-01": ("0d9e2573", (0, 100, 840, 820)),
    "k-02": ("27b721ba", (0, 0, 960, 1060)),
    "k-03": ("2c060916", (0, 100, 840, 820)),
    "k-04": ("2fc85aa9", (0, 0, 920, 860)),
    "k-05": ("36fbd6f8", (0, 0, 1230, 720)),
    "k-06": ("4cbba8c9", (0, 110, 680, 1000)),
    "k-07": ("af32d234", (0, 0, 960, 1200)),
    "k-08": ("b6ececb3", (0, 0, 920, 1020)),
    "k-09": ("b6f2a2d9", (0, 0, 930, 1020)),
    "k-10": ("c5621d5a", (0, 0, 960, 920)),
    "k-11": ("dbdba5f6", (0, 0, 960, 960)),
    "k-12": ("fac8c166", (0, 0, 920, 770)),
    "k-13": ("fb456b5e", (0, 0, 920, 1020)),
}


def main(src_dir: str, out_dir: str) -> None:
    os.makedirs(out_dir, exist_ok=True)
    files = os.listdir(src_dir)
    for name, (prefix, box) in JOBS.items():
        src = next(f for f in files if f.startswith(prefix))
        im = ImageOps.exif_transpose(Image.open(os.path.join(src_dir, src))).convert("RGB").crop(box)
        im.thumbnail((900, 900), Image.LANCZOS)
        im.save(os.path.join(out_dir, name + ".jpg"), quality=80, optimize=True, progressive=True)


if __name__ == "__main__":
    main(os.path.expanduser(sys.argv[1]), sys.argv[2])
