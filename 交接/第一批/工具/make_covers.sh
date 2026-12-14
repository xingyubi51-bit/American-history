#!/bin/bash
# 用法: bash make_covers.sh [字体文件.otf]
# 依赖: ImageMagick(convert)。字体需要支持中文的粗体,例如 Noto Sans SC Black:
#   https://github.com/notofonts/noto-cjk/raw/main/Sans/SubsetOTF/SC/NotoSansSC-Black.otf
# 读取 封面/封面规格.tsv 和 封面/背景图/*.jpg,输出 封面/main|side/*.jpg 与 封面/series.jpg (1920x1080)
export LC_ALL=C.UTF-8
FONT="${1:-/tmp/fonts/black.otf}"
cd "$(dirname "$0")/.." || exit 1
W=1920; H=1080; YEL="#FFE23A"
tail -n +2 封面/封面规格.tsv | while IFS=$'\t' read -r id kind tag l1 l2 bl br bg; do
  case "$kind" in main) out="封面/main/$id.jpg";; side) out="封面/side/$id.jpg";; *) out="封面/series.jpg";; esac
  # 每行字号:按最长一行自适应,保证不超出左侧约 62% 宽度
  n1=${#l1}; n2=${#l2}; n=$(( n1 > n2 ? n1 : n2 )); ps=$(( 1060 / (n>5?n:5) )); [ $ps -gt 220 ] && ps=220
  convert "封面/背景图/$bg" -resize ${W}x${H}^ -gravity center -extent ${W}x${H} \
    -brightness-contrast -8x12 \
    \( -size ${H}x${W} gradient:'rgba(0,0,0,0.92)-rgba(0,0,0,0.0)' -rotate 270 \) -compose over -composite \
    \( -size ${W}x420 gradient:'rgba(0,0,0,0)-rgba(0,0,0,0.88)' \) -gravity south -compose over -composite \
    -fill '#E5322D' -draw "rectangle 96,84 110,152" \
    -font "$FONT" -fill white -gravity northwest -pointsize 54 -annotate +134+80 "$tag" \
    -fill black -pointsize $ps -stroke black -strokewidth 14 -annotate +96+300 "$l1" \
    -fill white -stroke none -pointsize $ps -annotate +96+300 "$l1" \
    -fill black -stroke black -strokewidth 14 -pointsize $ps -annotate +96+$((300+ps+30)) "$l2" \
    -fill "$YEL" -stroke none -pointsize $ps -annotate +96+$((300+ps+30)) "$l2" \
    -fill white -pointsize 50 -annotate +96+930 "$bl" \
    -fill 'rgba(255,255,255,0.6)' -draw "rectangle 560,930 564,990" \
    -fill white -pointsize 50 -annotate +592+930 "$br" \
    -quality 92 "$out"
  echo "ok $out"
done
