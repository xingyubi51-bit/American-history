#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
批量出封面:读 封面/封面规格.tsv + 封面/背景图/*.jpg,输出 封面/main/*.jpg (1280x720)
依赖: pip install pillow
字体: 工具/NotoSansSC-Black.otf (思源黑体 Black,开源 OFL)。没有就从
      https://github.com/notofonts/noto-cjk/raw/main/Sans/SubsetOTF/SC/NotoSansSC-Black.otf 下载
用法: 在「交接/第三批」目录下运行  python3 工具/make_covers.py [E33 E34 ...]
      字体缺失时请先下载(见上),或设置环境变量 US_FONT 指向字体文件。
      E36 的背景图由 工具/make_e36_bg.py 程序绘制,先运行它。
"""
import csv, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = os.environ.get("US_FONT") or os.path.join(ROOT, "工具", "NotoSansSC-Black.otf")
SPEC = os.path.join(ROOT, "封面", "封面规格.tsv")
BG_DIR = os.path.join(ROOT, "封面", "背景图")
OUT_DIR = os.path.join(ROOT, "封面", "main")
W, H = 1280, 720
os.makedirs(OUT_DIR, exist_ok=True)


def font(size):
    return ImageFont.truetype(FONT, size)


def fit(draw, text, max_w, start, minimum=60):
    size = start
    while size > minimum:
        f = font(size)
        b = draw.textbbox((0, 0), text, font=f)
        if b[2] - b[0] <= max_w:
            return f
        size -= 2
    return font(minimum)


def stroke_text(draw, xy, text, f, fill, stroke=7):
    draw.text(xy, text, font=f, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0))


def make(row):
    bg = Image.open(os.path.join(BG_DIR, row["背景图"])).convert("RGB")
    # 填满 16:9
    r = max(W / bg.width, H / bg.height)
    bg = bg.resize((int(bg.width * r) + 1, int(bg.height * r) + 1), Image.LANCZOS)
    bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H))

    # 左暗右亮渐变 + 底部暗条
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    for x in range(W):
        a = int(max(0, 215 - 215 * (x / (W * 0.78))))
        od.line([(x, 0), (x, H)], fill=(0, 0, 0, a))
    for y in range(H - 150, H):
        a = int(190 * (y - (H - 150)) / 150)
        od.line([(0, y), (W, y)], fill=(0, 0, 0, a))
    bg = Image.alpha_composite(bg.convert("RGBA"), ov)
    d = ImageDraw.Draw(bg)

    # 左上红色标签
    tag = row["标签(左上)"]
    ft = font(32)
    tb = d.textbbox((0, 0), tag, font=ft)
    tw, th = tb[2] - tb[0], tb[3] - tb[1]
    d.rectangle([40, 38, 40 + tw + 44, 38 + th + 30], fill=(196, 28, 28))
    d.text((62, 50 - tb[1] + 0), tag, font=ft, fill=(255, 255, 255))

    # 两行大字
    max_w = 780
    f1 = fit(d, row["大字1(白)"], max_w, 150)
    f2 = fit(d, row["大字2(黄)"], max_w, 150)
    y1 = 150
    b1 = d.textbbox((0, 0), row["大字1(白)"], font=f1)
    stroke_text(d, (46, y1 - b1[1]), row["大字1(白)"], f1, (255, 255, 255))
    y2 = y1 + (b1[3] - b1[1]) + 42
    b2 = d.textbbox((0, 0), row["大字2(黄)"], font=f2)
    stroke_text(d, (46, y2 - b2[1]), row["大字2(黄)"], f2, (255, 214, 0))

    # 底部:年代 | 标题
    fb = font(36)
    left = row["底部左"]
    right = row["底部右"]
    d.rectangle([40, H - 92, 40 + 4, H - 40], fill=(255, 214, 0))
    stroke_text(d, (58, H - 92), left, fb, (255, 214, 0), 4)
    lb = d.textbbox((0, 0), left, font=fb)
    stroke_text(d, (58 + lb[2] - lb[0] + 22, H - 92), "|  " + right, fb, (255, 255, 255), 4)

    out = os.path.join(OUT_DIR, row["id"] + ".jpg")
    bg.convert("RGB").save(out, quality=84, optimize=True)
    print("OK", out)


if __name__ == "__main__":
    with open(SPEC, encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh, delimiter="\t"))
    only = set(sys.argv[1:])
    for row in rows:
        if only and row["id"] not in only:
            continue
        make(row)
