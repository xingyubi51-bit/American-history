#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""程序绘制 E36 背景图(仿钞票花纹,无 AI 生成,右侧主体、左侧留黑)。用法: python3 工具/make_e36_bg.py"""
import math, os, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "封面", "背景图", "E36_bg.jpg")
FONT = os.environ.get("US_FONT") or os.path.join(ROOT, "工具", "NotoSansSC-Black.otf")
W, H = 1672, 941
random.seed(36)
img = Image.new("RGB", (W, H), (6, 18, 12))
px = img.load()
for y in range(H):
    for x in range(W):
        g = int(10 + 36 * max(0, (x - W * 0.35) / (W * 0.65)) ** 1.2)
        px[x, y] = (6 + g // 5, 14 + g, 10 + g // 3)
ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
cx, cy = int(W * 0.72), int(H * 0.5)
for k in range(46):
    R = 60 + k * 9; n = 5 + k % 7; a = 6 + k * 0.45; pts = []
    for i in range(0, 721):
        t = math.radians(i / 2); r = R + a * math.sin(n * t) + 0.5 * a * math.sin((n + 3) * t)
        pts.append((cx + r * math.cos(t) * 1.35, cy + r * math.sin(t)))
    d.line(pts, fill=(120, 190, 130, 70), width=1)
for i in range(0, 60):
    d.rectangle([int(W * 0.40) + i * 3, 40 + i * 3, W - 40 - i * 3, H - 40 - i * 3], outline=(150, 210, 150, max(8, 60 - i)), width=1)
img = Image.alpha_composite(img.convert("RGBA"), ov).filter(ImageFilter.GaussianBlur(0.6))
d = ImageDraw.Draw(img)
f1 = ImageFont.truetype(FONT, 88); f2 = ImageFont.truetype(FONT, 30)
d.text((int(W * 0.47), int(H * 0.66)), "$1,000,000,000", font=f1, fill=(205, 235, 200, 215), stroke_width=3, stroke_fill=(10, 40, 20, 255))
d.text((int(W * 0.47), int(H * 0.78)), "ONE BILLION DOLLARS · 51st CONGRESS", font=f2, fill=(205, 235, 200, 190))
os.makedirs(os.path.dirname(OUT), exist_ok=True)
img.convert("RGB").save(OUT, quality=88)
print("OK", OUT)
