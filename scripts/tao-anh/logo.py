#!/usr/bin/env python3
"""Tách logo Thiên Phú (ảnh khách gửi, nền trắng xám) thành ảnh nền trong suốt cho web.

Ra: img/logo-mark.png (biểu tượng tròn, 192px), img/logo-full.png (biểu tượng + chữ),
    img/favicon.png (64px), img/apple-touch-icon.png (180px, nền trắng).
Chạy: python3 scripts/tao-anh/logo.py <ảnh logo gốc> img
"""
import sys
from pathlib import Path

from PIL import Image

EMBLEM_BOTTOM = 700   # biểu tượng nằm trên dòng chữ "THIÊN PHÚ"
TEXT_BOTTOM = 980     # hết dòng "CHUYÊN NGHIỆP • TẬN TÂM • AN TOÀN"


def knock_out_background(im: Image.Image) -> Image.Image:
    """Điểm gần trắng, ít màu → trong suốt; viền chuyển mềm để không răng cưa."""
    rgba = im.convert("RGBA")
    px = rgba.load()
    w, h = rgba.size
    for y in range(h):
        for x in range(w):
            r, g, b, _ = px[x, y]
            light, sat = min(r, g, b), max(r, g, b) - min(r, g, b)
            if sat > 40:
                continue
            # 200 → đục hoàn toàn, 232 → trong suốt hoàn toàn
            a = max(0, min(255, int((232 - light) * 255 / 32)))
            px[x, y] = (r, g, b, a)
    return rgba


def bbox(im: Image.Image, top: int, bottom: int) -> tuple[int, int, int, int]:
    part = im.crop((0, top, im.width, bottom))
    box = part.getchannel("A").point(lambda a: 255 if a > 40 else 0).getbbox()
    return box[0], box[1] + top, box[2], box[3] + top


def square(im: Image.Image, pad: int = 6) -> Image.Image:
    side = max(im.size) + pad * 2
    out = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    out.paste(im, ((side - im.width) // 2, (side - im.height) // 2), im)
    return out


def main(src: str, out_dir: str) -> None:
    out = Path(out_dir)
    clean = knock_out_background(Image.open(src).convert("RGB"))
    mark = square(clean.crop(bbox(clean, 0, EMBLEM_BOTTOM)))
    mark.resize((192, 192), Image.LANCZOS).save(out / "logo-mark.png", optimize=True)
    mark.resize((64, 64), Image.LANCZOS).save(out / "favicon.png", optimize=True)
    touch = Image.new("RGBA", (180, 180), (255, 255, 255, 255))
    small = mark.resize((156, 156), Image.LANCZOS)
    touch.paste(small, (12, 12), small)
    touch.convert("RGB").save(out / "apple-touch-icon.png", optimize=True)
    full = clean.crop(bbox(clean, 0, TEXT_BOTTOM))
    full.thumbnail((640, 640), Image.LANCZOS)
    full.save(out / "logo-full.png", optimize=True)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
