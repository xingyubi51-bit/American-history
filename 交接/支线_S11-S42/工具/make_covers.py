#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
批量出封面:读 封面/封面规格.tsv + 封面/背景图/*.jpg,输出 封面/side/*.jpg (1280x720)
依赖: pip install pillow
字体: 工具/NotoSansSC-Black.otf(思源黑体 Black,开源 OFL),没有就下载:
  https://github.com/notofonts/noto-cjk/raw/main/Sans/SubsetOTF/SC/NotoSansSC-Black.otf
用法: 在仓库根目录运行  python3 工具/make_covers.py        (只出某几张: python3 工具/make_covers.py S02 S03)
类型为 main 的行输出到 封面/main/,side 的输出到 封面/side/。
"""
import csv, os, sys
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = os.environ.get("COVER_FONT") or os.path.join(ROOT, "工具", "NotoSansSC-Black.otf")
SPEC = os.path.join(ROOT, "封面", "封面规格.tsv")
BG_DIR = os.path.join(ROOT, "封面", "背景图")
W, H = 1280, 720

def font(size): return ImageFont.truetype(FONT, size)

def fit(draw, text, max_w, start, minimum=60):
    size = start
    while size > minimum:
        f = font(size); b = draw.textbbox((0, 0), text, font=f)
        if b[2] - b[0] <= max_w: return f
        size -= 2
    return font(minimum)

def stroke_text(draw, xy, text, f, fill, stroke=7):
    draw.text(xy, text, font=f, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0))

def make(row):
    bg = Image.open(os.path.join(BG_DIR, row["背景图"])).convert("RGB")
    r = max(W / bg.width, H / bg.height)
    bg = bg.resize((int(bg.width * r) + 1, int(bg.height * r) + 1), Image.LANCZOS)
    x0, y0 = (bg.width - W) // 2, (bg.height - H) // 2
    bg = bg.crop((x0, y0, x0 + W, y0 + H))
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for x in range(W):
        od.line([(x, 0), (x, H)], fill=(0, 0, 0, int(max(0, 215 - 215 * (x / (W * 0.78))))))
    for y in range(H - 150, H):
        od.line([(0, y), (W, y)], fill=(0, 0, 0, int(190 * (y - (H - 150)) / 150)))
    bg = Image.alpha_composite(bg.convert("RGBA"), ov); d = ImageDraw.Draw(bg)
    tag = row["标签(左上)"]; ft = font(32); tb = d.textbbox((0, 0), tag, font=ft)
    tw, th = tb[2] - tb[0], tb[3] - tb[1]
    d.rectangle([40, 38, 40 + tw + 44, 38 + th + 30], fill=(196, 28, 28))
    d.text((62, 50 - tb[1]), tag, font=ft, fill=(255, 255, 255))
    max_w = 800
    t1, t2 = row["大字1(白)"], row["大字2(黄)"]
    f1 = fit(d, t1, max_w, 150); f2 = fit(d, t2, max_w, 150)
    b1 = d.textbbox((0, 0), t1, font=f1); y1 = 150
    stroke_text(d, (46, y1 - b1[1]), t1, f1, (255, 255, 255))
    y2 = y1 + (b1[3] - b1[1]) + 42; b2 = d.textbbox((0, 0), t2, font=f2)
    stroke_text(d, (46, y2 - b2[1]), t2, f2, (255, 214, 0))
    fb = font(36); left, right = row["底部左"], row["底部右"]
    d.rectangle([40, H - 92, 44, H - 40], fill=(255, 214, 0))
    stroke_text(d, (58, H - 92), left, fb, (255, 214, 0), 4)
    lb = d.textbbox((0, 0), left, font=fb)
    stroke_text(d, (58 + lb[2] - lb[0] + 22, H - 92), "|  " + right, fb, (255, 255, 255), 4)
    out_dir = os.path.join(ROOT, "封面", row["类型"]); os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, row["id"] + ".jpg")
    bg.convert("RGB").save(out, quality=84, optimize=True); print("OK", out)

if __name__ == "__main__":
    with open(SPEC, encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh, delimiter="\t"))
    only = set(sys.argv[1:])
    for row in rows:
        if only and row["id"] not in only: continue
        make(row)
