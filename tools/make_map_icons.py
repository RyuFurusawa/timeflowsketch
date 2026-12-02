#!/usr/bin/env python3
"""3 つのマップと 3 つの適用モードのアイコンを、アプリの MapSymbols（MapEditorView.swift）と同じ形で作る。
マップは編集対象と同じ緑の丸、適用モードはほかのボタンと同じ暗い丸に、白い記号を置く。
使い方: symbol_paths rectangle.split.3x1 rectangle.split.1x2 > p.json（symbol_paths はアプリの tools/siteassets）
        make_map_icons.py p.json <出力フォルダ>..."""
import json, math, sys
G = json.load(open(sys.argv[1]))
GREEN, DARK = "#1a9e4a", "#1c1c1e"
def sym(n, box):
    g = G[n]; s = box / max(g["w"], g["h"]); mx, my = g["x"] + g["w"]/2, g["y"] + g["h"]/2
    return f'<path fill="#fff" d="{g["d"]}" transform="translate(32 32) scale({s:.4f}) translate({-mx:.3f} {-my:.3f})"/>'
def stroke(d, w): return f'<path fill="none" stroke="#fff" stroke-width="{w:.2f}" stroke-linecap="round" stroke-linejoin="round" d="{d}"/>'
def time(side):
    # square.stack.3d.down.right を左右反転した形。SF Symbols の輪郭は重なりの「抜き」を含み、塗ると潰れるので線で描く
    k = side/680; P = lambda x, y: f"{32 + (x-462)*k:.2f} {32 + (y-440)*k:.2f}"
    path = lambda pts: "M" + "L".join(P(*q) for q in pts)
    return stroke(path([(193,270),(485,425),(485,755),(193,595)]) + "Z" + path([(322,193),(611,352),(611,688)])
                  + path([(443,126),(732,282),(732,618)]), 50*k)
def rate(side):
    r, line, cx, cy = side*.4, side*.09, 32, 32 + side*.06
    pts = []
    for i in range(49):
        t = math.radians(-30 + 240*i/48); pts.append(f"{cx + r*math.cos(t):.2f} {cy - r*math.sin(t):.2f}")
    k = r*.62*math.cos(math.pi/4)
    return stroke("M" + "L".join(pts) + f"M{cx} {cy:.2f}L{cx+k:.2f} {cy-k:.2f}", line)
def space(side):
    widths, gap, h, slope = [.12, .26, 0], .12, .52, .4
    tw = sum(widths) + gap*2; s = side/(h + tw*slope + .22)
    x0, y0, x, d = 32 - tw*s/2, 32 - (h + tw*slope)*s/2, 0, ""
    for w in widths:
        a, t = x0 + x*s, y0 + x*slope*s
        if w == 0: d += f"M{a:.2f} {t:.2f}V{t+h*s:.2f}"
        else: d += f"M{a:.2f} {t:.2f}L{a+w*s:.2f} {t+w*slope*s:.2f}V{t+(w*slope+h)*s:.2f}L{a:.2f} {t+h*s:.2f}Z"
        x += w + gap
    return stroke(d, s*.075)
ICONS = {"map_time": (GREEN, time(38)), "map_rate": (GREEN, rate(44)), "map_space": (GREEN, space(42)),
         "mode_v": (DARK, sym("rectangle.split.3x1", 38)), "mode_h": (DARK, sym("rectangle.split.1x2", 38)),
         "mode_s": (DARK, sym("rectangle.split.3x1", 38) + sym("rectangle.split.1x2", 38))}
for out in sys.argv[2:]:
    for n, (bg, body) in ICONS.items():
        open(f"{out}/{n}.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64"><circle cx="32" cy="32" r="32" fill="{bg}"/>{body}</svg>\n')
