#!/usr/bin/env python3
"""トップ画面の写真に番号を振った図と、入力のビューの全体写真を作る。

番号は本文の説明の順（index.html の「1. 画面の見かた」で使う丸数字と同じ）。
写真の左右に余白を足し、余白に置いた番号から細い線で指す。
元の写真は冊子と同じもの（../booklet_src/img_{ja,en}/top.png・inputview.png、860×1869）。

  /usr/bin/python3 tools/make_numbered.py
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HERE)
BK = os.path.join(SITE, '..', 'booklet_src')
COL = (255, 92, 56)          # 番号の丸と線の色（本文の丸数字と同じ）
R = 30                       # 丸の半径（元の写真の画素）
M = 120                      # 左右に足す余白
FONT = ImageFont.truetype('/System/Library/Fonts/HelveticaNeue.ttc', 38, index=1)  # Bold

# (番号, 指す点 x, y, 余白の側 'L' / 'R')  座標は元の写真（860×1869）の画素
TOP = [
    (1, 70, 330, 'L'),    # 入力映像
    (2, 70, 870, 'L'),    # マップ画像
    (3, 70, 1290, 'L'),   # 出力映像
    (4, 118, 621, 'L'),   # 使用範囲のバー（左のハンドル）
    (5, 778, 1164, 'R'),  # 音声出力切り替え
    (6, 778, 1527, 'R'),  # 出力映像のフルスクリーン
    (7, 778, 540, 'R'),   # 入力映像の同じボタン（入力のビュー）
    (8, 84, 1730, 'L'),   # 読み込み
]


def numbered(src, dst, marks):
    im = Image.open(src).convert('RGB')
    W, H = im.size
    bg = (20, 20, 22)
    out = Image.new('RGB', (W + 2 * M, H), bg)
    out.paste(im, (M, 0))
    d = ImageDraw.Draw(out)
    for n, x, y, side in marks:
        px, py = x + M, y
        cx = M // 2 if side == 'L' else W + M + M // 2
        d.line([(cx, py), (px, py)], fill=COL, width=4)
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=COL)
        d.ellipse([cx - R, py - R, cx + R, py + R], fill=COL, outline=(255, 255, 255), width=3)
        d.text((cx, py + 1), str(n), font=FONT, fill=(255, 255, 255), anchor='mm')
    out = out.resize((out.width * 3 // 4, out.height * 3 // 4), Image.LANCZOS)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    out.save(dst, quality=86)
    print(dst, out.size)


def plain(src, dst):
    im = Image.open(src).convert('RGB')
    im = im.resize((im.width * 3 // 4, im.height * 3 // 4), Image.LANCZOS)
    im.save(dst, quality=86)
    print(dst, im.size)


for L in ('ja', 'en'):
    numbered(os.path.join(BK, f'img_{L}', 'top.png'), os.path.join(SITE, 'shots', 'full', L, 'top_numbered.jpg'), TOP)
    plain(os.path.join(BK, f'img_{L}', 'inputview.png'), os.path.join(SITE, 'shots', 'full', L, 'inputview.jpg'))
