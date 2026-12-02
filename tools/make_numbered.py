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

# (番号, 指す点 x, y, 番号の置き場所)  座標は元の写真（860×1869）の画素
# 置き場所は 'L' / 'R'（左右の余白、指す点と同じ高さ）か、写真の中の (x, y)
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

# 編集画面（../booklet_src/img_{L}/editor.png）。画面の上から順
EDITOR = [
    (1, 200, 186, (200, 256)),   # 編集対象と適用モード
    (2, 392, 204, (392, 256)),   # パラメータ
    (3, 482, 204, (482, 256)),   # サウンド
    (4, 702, 212, (702, 256)),   # 表示切替
    (5, 812, 144, 'R'),          # 閉じる（トップ画面へ）
    (6, 60, 520, 'L'),           # 並べたビュー（出力映像・立体グラフ）
    (7, 60, 840, 'L'),           # 編集しているマップ（緑の札）
    (8, 692, 704, (692, 652)),   # 範囲指定
    (9, 802, 712, 'R'),          # ルック
    (10, 38, 1570, 'L'),         # 調整パネル（選んだ編集モードの道具）
    (11, 30, 1770, 'L'),         # 共通の道具（取り消す・反転・ブラー・ガンマ・ノイズ）
    (12, 830, 1770, 'R'),        # 編集モード（描画・グラデ・モーション・切り分け・塗りつぶし）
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
        if isinstance(side, tuple):
            cx, py2 = side[0] + M, side[1]
        else:
            cx, py2 = (M // 2 if side == 'L' else W + M + M // 2), py
        d.line([(cx, py2), (px, py)], fill=COL, width=4)
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=COL)
        d.ellipse([cx - R, py2 - R, cx + R, py2 + R], fill=COL, outline=(255, 255, 255), width=3)
        d.text((cx, py2 + 1), str(n), font=FONT, fill=(255, 255, 255), anchor='mm')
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
    numbered(os.path.join(BK, f'img_{L}', 'editor.png'), os.path.join(SITE, 'shots', 'full', L, 'editor_numbered.jpg'), EDITOR)
    plain(os.path.join(BK, f'img_{L}', 'inputview.png'), os.path.join(SITE, 'shots', 'full', L, 'inputview.jpg'))
