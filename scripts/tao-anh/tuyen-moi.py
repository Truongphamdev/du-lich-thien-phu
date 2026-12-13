#!/usr/bin/env python3
"""Poster cho bộ 18 tuyến (12/2026): cắt vùng không chữ từ poster gốc rồi ghép logo + tiêu đề + giá + hotline.
Ảnh gốc lấy từ lịch sử git (bản chưa sửa giá), ví dụ:
  for n in dalat quynhon vungtau saigon phanthiet camranh tuyhoa phanrang; do git show 9a55266^:img/dest-$n.jpg > SRC/$n.jpg; done
  cp img/gal-*.jpg SRC/
Chạy: python3 scripts/tao-anh/tuyen-moi.py SRC img"""
import os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compose

SIZE = (1200, 900)
# tên ảnh ra: (ảnh nguồn, vùng cắt 4:3 không dính chữ, tiêu đề, dòng phụ)
JOBS = {
    "r-hcm-muine":    ("phanthiet",      (150, 350, 870, 890),   "TP.HCM – MŨI NÉ",             "TP. Hồ Chí Minh – Mũi Né · 200 km · từ 1.400.000đ"),
    "r-hcm-dalat":    ("gal-dalat-road", (250, 350, 1077, 970),  "TP.HCM – ĐÀ LẠT",             "TP. Hồ Chí Minh – Đà Lạt · 300 km · từ 2.400.000đ"),
    "r-hcm-vungtau":  ("vungtau",        (500, 255, 1013, 640),  "TP.HCM – VŨNG TÀU",           "TP. Hồ Chí Minh – Vũng Tàu · 100 km · từ 900.000đ"),
    "r-hcm-nhatrang": ("gal-nhatrang",   (100, 340, 800, 865),   "TP.HCM – NHA TRANG",          "TP. Hồ Chí Minh – Nha Trang · 420 km · từ 2.700.000đ"),
    "r-hcm-sbcr":     ("gal-airport",    (150, 240, 650, 615),   "TP.HCM – SÂN BAY CAM RANH",   "TP. Hồ Chí Minh – Sân bay Cam Ranh · 390 km · từ 2.700.000đ"),
    "r-hcm-cantho":   ("saigon",         (20, 300, 447, 620),    "TP.HCM – CẦN THƠ",            "TP. Hồ Chí Minh – Cần Thơ · 165 km · từ 1.400.000đ"),
    "r-sbcr-nhatrang":("camranh",        (300, 450, 1027, 995),  "SÂN BAY CAM RANH – NHA TRANG", "Sân bay Cam Ranh – Nha Trang · 35 km · từ 300.000đ"),
    "r-sbcr-dalat":   ("dalat",          (80, 300, 747, 800),    "SÂN BAY CAM RANH – ĐÀ LẠT",   "Sân bay Cam Ranh – Đà Lạt · 160 km · từ 1.000.000đ"),
    "r-sbcr-muine":   ("phanthiet",      (330, 350, 1050, 890),  "SÂN BAY CAM RANH – MŨI NÉ",   "Sân bay Cam Ranh – Mũi Né · 210 km · từ 1.400.000đ"),
    "r-muine-dalat":  ("gal-dalat-road", (100, 350, 927, 970),   "MŨI NÉ – ĐÀ LẠT",             "Mũi Né – Đà Lạt · 160 km · từ 1.400.000đ"),
    "r-muine-vungtau":("vungtau",        (80, 250, 593, 635),    "MŨI NÉ – VŨNG TÀU",           "Mũi Né – Vũng Tàu · 170 km · từ 1.400.000đ"),
    "r-muine-camranh":("phanrang",       (200, 370, 1050, 1007), "MŨI NÉ – CAM RANH",           "Mũi Né – Cam Ranh · 200 km · từ 1.400.000đ"),
    "r-dalat-camranh":("camranh",        (100, 420, 827, 965),   "ĐÀ LẠT – CAM RANH",           "Đà Lạt – Cam Ranh · 160 km · từ 1.000.000đ"),
    "r-dalat-nhatrang":("dalat",         (400, 300, 1067, 800),  "ĐÀ LẠT – NHA TRANG",          "Đà Lạt – Nha Trang · 140 km · từ 900.000đ"),
    "r-nhatrang-phuyen":("tuyhoa",       (200, 420, 1000, 1020), "NHA TRANG – PHÚ YÊN",         "Nha Trang – Phú Yên · 110 km · từ 1.000.000đ"),
    "r-nhatrang-quynhon":("quynhon",     (500, 330, 1153, 820),  "NHA TRANG – QUY NHƠN",        "Nha Trang – Quy Nhơn · 230 km · từ 1.600.000đ"),
    "r-dalat-phuyen": ("tuyhoa",         (0, 500, 700, 1025),    "ĐÀ LẠT – PHÚ YÊN",            "Đà Lạt – Phú Yên · 270 km · từ 1.600.000đ"),
    "r-dalat-quynhon":("quynhon",        (300, 340, 940, 820),   "ĐÀ LẠT – QUY NHƠN",           "Đà Lạt – Quy Nhơn · 380 km · từ 2.400.000đ"),
}

def main(src_dir, img_dir):
    for name, (src, box, title, sub) in JOBS.items():
        im = Image.open(os.path.join(src_dir, src + ".jpg")).convert("RGB").crop(box).resize(SIZE, Image.LANCZOS).convert("RGBA")
        s = min(SIZE[0] / 1200, SIZE[1] / 675)
        compose.badge(im, s)
        compose.footer(im, s, title, sub)
        im.convert("RGB").save(os.path.join(img_dir, name + ".jpg"), quality=82, optimize=True, progressive=True)
        print("ok", name)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
