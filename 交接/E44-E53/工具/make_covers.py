#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
批量出封面(第 3 批,E44–E53)
读  交接/第三批_E44-E53/封面规格.tsv  +  封面/背景图/Exx_bg.jpg
写  封面/main/Exx.jpg  (1280x720)

依赖:  pip install pillow
字体:  思源黑体 Black(OFL 开源)。查找顺序:
       1) 环境变量 COVER_FONT
       2) 工具/NotoSansSC-Black.otf
       3) 当前目录下 NotoSansSC-Black.otf
       没有就下载:
       https://github.com/notofonts/noto-cjk/raw/main/Sans/SubsetOTF/SC/NotoSansSC-Black.otf
用法:  在仓库根目录运行
       python3 交接/第三批_E44-E53/工具/make_covers.py          # 全部
       python3 交接/第三批_E44-E53/工具/make_covers.py E47 E50  # 只出指定几张
"""
import csv, os, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
BATCH = HERE.parent
ROOT = BATCH.parent.parent          # 仓库根目录
SPEC = BATCH / "封面规格.tsv"
BG_DIR = ROOT / "封面" / "背景图"
OUT_DIR = ROOT / "封面" / "main"
W, H = 1280, 720
OUT_DIR.mkdir(parents=True, exist_ok=True)


def find_font():
    for p in [os.environ.get("COVER_FONT"), HERE / "NotoSansSC-Black.otf", Path("NotoSansSC-Black.otf")]:
        if p and Path(p).exists():
            return str(p)
    sys.exit("找不到字体 NotoSansSC-Black.otf,见脚本顶部说明")


FONT = find_font()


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
    bg = Image.open(BG_DIR / row["背景图"]).convert("RGB")
    r = max(W / bg.width, H / bg.height)
    bg = bg.resize((int(bg.width * r) + 1, int(bg.height * r) + 1), Image.LANCZOS)
    bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2,
                  (bg.width - W) // 2 + W, (bg.height - H) // 2 + H))

    # 左暗右亮渐变 + 底部暗条,保证大字在缩略图里读得出来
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
    d.text((62, 50 - tb[1]), tag, font=ft, fill=(255, 255, 255))

    # 两行大字:白 + 黄
    max_w = 780
    t1, t2 = row["大字1(白)"], row["大字2(黄)"]
    f1 = fit(d, t1, max_w, 150)
    f2 = fit(d, t2, max_w, 150)
    y1 = 150
    b1 = d.textbbox((0, 0), t1, font=f1)
    stroke_text(d, (46, y1 - b1[1]), t1, f1, (255, 255, 255))
    y2 = y1 + (b1[3] - b1[1]) + 42
    b2 = d.textbbox((0, 0), t2, font=f2)
    stroke_text(d, (46, y2 - b2[1]), t2, f2, (255, 214, 0))

    # 底部:年代 | 标题
    fb = font(36)
    left, right = row["底部左"], row["底部右"]
    d.rectangle([40, H - 92, 44, H - 40], fill=(255, 214, 0))
    stroke_text(d, (58, H - 92), left, fb, (255, 214, 0), 4)
    lb = d.textbbox((0, 0), left, font=fb)
    stroke_text(d, (58 + lb[2] - lb[0] + 22, H - 92), "|  " + right, fb, (255, 255, 255), 4)

    out = OUT_DIR / (row["id"] + ".jpg")
    bg.convert("RGB").save(out, quality=86, optimize=True)
    print("OK", out)


if __name__ == "__main__":
    with open(SPEC, encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh, delimiter="\t"))
    only = set(sys.argv[1:])
    for row in rows:
        if only and row["id"] not in only:
            continue
        make(row)
