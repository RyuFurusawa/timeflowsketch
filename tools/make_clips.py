#!/usr/bin/env python3
"""説明の横に置く「切り抜き」を作る: python3 tools/make_clips.py

画面写真の要る所だけを、決まった比率で切り抜いて shots/clip/<ja|en>/<名前>.jpg に書く。
比率は 2 種類だけ（見た目をそろえるため）:
  box   … 4:3（画面の一部）   720×540
  strip … 5:2（横長の帯・道具の段） 720×288
表の 1 行 = (名前, 元の画像, x, y, 幅, 種類)。高さは比率から決まる。
元の画像は shots/ からの相対パス（{L} は ja / en）。"bk:" で始まるものは冊子の画像
（../booklet_src/img_{L}/）。
"""
import os, sys
from PIL import Image

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BK = os.path.join(HERE, "..", "booklet_src")
RATIO = {"box": (4, 3, 720, 540), "strip": (5, 2, 720, 288)}

CLIPS = [
    # 1. 画面の見かた
    ("top_range",      "v132/{L}/top_range.png",        44,    0, 740, "box"),
    ("top_fullscreen", "bk:top.png",                    330, 1250, 530, "box"),
    ("view_menu",      "v132/{L}/menu_open.png",          0,   20, 828, "box"),
    ("pane_menu",      "v132/{L}/pane_menu.png",          0,  180, 828, "box"),
    ("fullscreen_clean","v132/{L}/fullscreen_clean.png",  0,  250, 828, "box"),
    ("input_view",     "v132/{L}/input_view.png",         0,  170, 828, "box"),
    ("slant",          "v135/{L}/slant.png",              0,  640, 828, "box"),
    ("apply_to_maps",  "v132/{L}/input_view.png",       207,  575, 414, "box"),
    ("input_menu",     "v132/{L}/input_menu.png",         0,    0, 828, "box"),
    ("plot_focus",     "v132/{L}/input_plot_focus.png",   0,  558, 828, "box"),
    ("volume",         "v132/{L}/volume.png",             0,  300, 828, "box"),
    ("volume_translucent","v132/{L}/volume_translucent.png",0,300, 828, "box"),
    ("plot_menu",      "v132/{L}/plot_menu.png",          0,   90, 828, "box"),
    ("keying",         "v132/{L}/input_keying.png",       0,    0, 828, "box"),
    ("plot2d",         "v132/{L}/plot2d.png",             0,    0, 828, "box"),
    ("dock",           "bk:top.png",                      0, 1525, 860, "strip"),
    ("settings_loading","v15/{L}/settings_loading.png",   0,  170, 828, "box"),
    # 2. マップを描く
    ("top_map_tools",  "bk:top.png",                      0,  640, 860, "box"),
    ("contour",        "v136/{L}/contour.png",            0,  725, 828, "box"),
    ("readout",        "v136/{L}/readout.png",            0,  725, 828, "box"),
    ("tool_row",       "v136/{L}/noise.png",              0,  804, 828, "strip"),
    ("noise",          "v136/{L}/noise.png",              0,  514, 828, "box"),
    ("editor_3pane",   "v132/{L}/editor_3pane.png",       0,  300, 828, "box"),
    ("tool_focus",     "v132/{L}/editor_tool_focus.png",  0,  700, 828, "box"),
    ("map_stack",      "v132/{L}/map_stack.png",          0,  420, 828, "box"),
    ("editor_quad",    "v132/{L}/editor_quad.png",        0,  100, 828, "box"),
    ("map_menu",       "v132/{L}/map_menu.png",           0,  180, 828, "box"),
    ("edit_region",    "v132/{L}/edit_region.png",        0,    0, 828, "box"),
    # 3. 生成や塗りつぶし
    ("methods_row",    "bk:params.png",                   0,  897, 506, "strip"),
    ("gradient",       "bk:loop3.png",                    0,  570, 506, "box"),
    ("fill",           "v135/{L}/fill.png",               0,   10, 828, "strip"),
    ("combined_plot",  "v135/{L}/combined_plot.png",      0,    0, 828, "box"),
    ("cut_free",       "v132/{L}/cut_free.png",           0,    0, 828, "box"),
    ("cut_straight",   "v132/{L}/cut_straight_start.png", 0,    0, 828, "box"),
    ("cut_polygon",    "v132/{L}/cut_polygon.png",        0,    0, 828, "box"),
    ("cut_handles",    "v132/{L}/cut_handles.png",        0,    0, 828, "box"),
    # 4. 書き出す
    ("viewer_export",  "v136/{L}/viewer_export.png",      0,    0, 828, "strip"),
    ("export_still",   "v132/{L}/top_still.png",          0,  799, 828, "strip"),
    # 適用モード・サウンド
    ("params",         "bk:params.png",                   0,   60, 506, "box"),
    ("params_info",    "v129/{L}/params_info.png",        0,    0, 828, "box"),
    ("sound_info",     "v129/{L}/sound_info.png",         0,    0, 828, "box"),
    ("sound",          "v135/{L}/sound.png",              0,  150, 828, "box"),
    # ライブカメラ
    ("live_start",     "bk:first.png",                    0,  330, 506, "box"),
]

def main():
    made = 0
    for L in ("ja", "en"):
        out = os.path.join(HERE, "shots", "clip", L)
        os.makedirs(out, exist_ok=True)
        for name, src, x, y, w, kind in CLIPS:
            p = os.path.join(BK, f"img_{L}", src[3:]) if src.startswith("bk:") else os.path.join(HERE, "shots", src.format(L=L))
            if not os.path.exists(p):
                print("skip (no source):", L, name); continue
            rw, rh, ow, oh = RATIO[kind]
            h = round(w * rh / rw)
            im = Image.open(p).convert("RGB")
            if y + h > im.height:
                y2 = max(0, im.height - h)
                if y2 + h > im.height:
                    print("too short:", L, name, im.size, "need", h); continue
                y = y2
            im.crop((x, y, x + w, y + h)).resize((ow, oh), Image.LANCZOS).save(
                os.path.join(out, name + ".jpg"), quality=88, optimize=True)
            made += 1
    print("made", made)

if __name__ == "__main__":
    sys.exit(main())
