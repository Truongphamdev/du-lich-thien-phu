"""Làm ảnh xe thật (khách gửi, ảnh dọc) thành ảnh ngang 800x480 cho web, che biển số.

Chạy: python3 scripts/tao-anh/xe-that.py <ảnh 9 chỗ> <ảnh 16 chỗ> img/p
"""
import sys
from pathlib import Path

from PIL import Image, ImageFilter

OUT_SIZE = (800, 480)
BLUR_PLATE = 14

# (vùng biển số cần che, khung cắt quanh xe) theo toạ độ ảnh gốc 958/960 x 1280
JOBS = {
    "c-9.jpg": {"plates": [(836, 790, 886, 826)], "box": (0, 520, 958, 1250)},
    "c-16.jpg": {"plates": [(180, 948, 336, 1018)], "box": (0, 380, 960, 1100)},
}


def hide_plates(img: Image.Image, plates: list) -> Image.Image:
    """Trả về ảnh mới đã làm mờ mạnh các vùng biển số."""
    out = img.copy()
    for box in plates:
        out.paste(img.crop(box).filter(ImageFilter.GaussianBlur(BLUR_PLATE)), box[:2])
    return out


def to_landscape(img: Image.Image, box: tuple) -> Image.Image:
    """Cắt quanh xe rồi đặt giữa nền mờ của chính ảnh để đủ tỉ lệ 5:3."""
    car = img.crop(box)
    w, h = OUT_SIZE
    scale = h / car.height
    car = car.resize((round(car.width * scale), h), Image.LANCZOS)
    bg = img.crop(box).resize(OUT_SIZE, Image.LANCZOS).filter(ImageFilter.GaussianBlur(24))
    bg.paste(car, ((w - car.width) // 2, 0))
    return bg


def main(src9: str, src16: str, out_dir: str) -> None:
    for name, src in (("c-9.jpg", src9), ("c-16.jpg", src16)):
        job = JOBS[name]
        img = Image.open(src).convert("RGB")
        done = to_landscape(hide_plates(img, job["plates"]), job["box"])
        done.save(Path(out_dir) / name, quality=84, optimize=True, progressive=True)
        print("Đã làm", name)


if __name__ == "__main__":
    main(*sys.argv[1:4])
