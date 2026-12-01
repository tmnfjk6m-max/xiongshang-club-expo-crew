# -*- coding: utf-8 -*-
"""生成「訊號走向・一進二出」流程圖（SVG）：樂器 → DI 直通盒 → 音箱＋混音系統。"""
import pathlib

W, H = 1600, 700
INK = "#2b2b2b"
PAPER = "#f6f3ec"
LINE = "#c9c3b4"
GREEN = "#2f7d4f"
BLUE = "#2f8fe0"
GREY = "#6f6b61"
FONT = "'Noto Sans CJK TC','PingFang TC','Hiragino Sans CNS',sans-serif"

out = []


def add(s):
    out.append(s)


def txt(x, y, s, size=22, fill=INK, weight="400", anchor="middle", ls=0, op=1.0):
    add(f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" '
        f'text-anchor="{anchor}" letter-spacing="{ls}" opacity="{op}">{s}</text>')


def box(x, y, w, h, main, sub="", fill="#fffdf7", stroke=LINE, rx=14, size=26):
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>')
    if sub:
        txt(x + w / 2, y + h / 2 - 4, main, size, INK, "700")
        txt(x + w / 2, y + h / 2 + 30, sub, 19, GREY, "400")
    else:
        txt(x + w / 2, y + h / 2 + 8, main, size, INK, "700")


def arrow(x1, y1, x2, y2, label="", dash=False, color=INK, lx=None, ly=None, curve=0):
    """箭頭：直線或水平收尾之貝茲曲線，末端一律畫向右三角。"""
    if curve:
        d = f"M {x1} {y1} C {x1+curve} {y1}, {x2-curve} {y2}, {x2} {y2}"
    else:
        d = f"M {x1} {y1} L {x2} {y2}"
    dash_attr = ' stroke-dasharray="14 10"' if dash else ''
    add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="3"{dash_attr}/>')
    add(f'<polygon points="{x2},{y2} {x2-16},{y2-9} {x2-16},{y2+9}" fill="{color}"/>')
    if label:
        mx = lx if lx is not None else (x1 + x2) / 2
        my = ly if ly is not None else (y1 + y2) / 2 - 14
        txt(mx, my, label, 18, color, "500")


def badge(cx, cy, n, color=INK):
    add(f'<circle cx="{cx}" cy="{cy}" r="17" fill="{color}"/>')
    txt(cx, cy + 6, n, 17, "#fff", "700")


def style_defs():
    add(f'<style>text{{font-family:{FONT};}}</style>')


add(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">')
add(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')
style_defs()

# ── 樂器 ───────────────────────────────────────────────────────────
INY = 300
box(60, INY - 66, 264, 132, "樂器", "吉他／貝斯／鍵盤")
txt(192, INY + 92, "自樂器 Output 出 6.3 mm TS", 19, GREY, "400")

# ── DI 直通盒 ────────────────────────────────────────────────────
DX, DW = 430, 400
add(f'<rect x="{DX}" y="120" width="{DW}" height="440" rx="18" fill="#fffdf7" stroke="{INK}" stroke-width="2"/>')
txt(DX + DW / 2, 162, "DI 直通盒", 27, INK, "700")
txt(DX + DW / 2, 192, "乙面朝樂器與音箱・甲面朝混音", 18, GREY, "400")

ports = [
    ("INPUT", "6.3 mm 進", 250, GREEN),
    ("LINK", "6.3 mm 直通出", 350, BLUE),
    ("OUTPUT", "XLR 平衡出", 450, INK),
]
for name, sub, py, col in ports:
    add(f'<rect x="{DX+50}" y="{py}" width="{DW-100}" height="62" rx="10" fill="#fdfbf4" stroke="{LINE}"/>')
    add(f'<rect x="{DX+50}" y="{py}" width="7" height="62" rx="3" fill="{col}"/>')
    txt(DX + 80, py + 26, name, 22, INK, "700", "start")
    txt(DX + 80, py + 50, sub, 17, GREY, "400", "start")

# ── 主訊號：樂器 → INPUT ─────────────────────────────────────────
arrow(324, INY, DX + 50 - 6, 281)
txt(414, 338, "6.3 mm 導線", 18, GREY, "500")

# ── LINK → 樂手音箱 ─────────────────────────────────────────────
SPK_X, SPK_Y = 1090, 150
box(SPK_X, SPK_Y, 330, 130, "樂手音箱", "Input 孔・樂手聽自己")
arrow(DX + DW, 381, SPK_X - 6, SPK_Y + 65, "", curve=70)
txt(938, 302, "LINK 直通", 18, BLUE, "700")
badge(DX + DW + 24, 366, "②", BLUE)

# ── OUTPUT → 混音系統 ───────────────────────────────────────────
MIX_Y = 420
box(SPK_X, MIX_Y, 330, 150, "混音系統", "XLR 入一軌 → 主系統送觀眾")
arrow(DX + DW, 481, SPK_X - 6, MIX_Y + 75, "", curve=70)
txt(938, 548, "XLR 平衡", 18, INK, "700")
badge(DX + DW + 24, 472, "③", INK)

badge(388, 291, "①", GREEN)

# ── 下註 ─────────────────────────────────────────────────────────
add(f'<line x1="60" y1="612" x2="{W-60}" y2="612" stroke="{LINE}" stroke-width="1.5"/>')
txt(60, 652, "一進二出：兩路同源，不分岔、不衰減；音箱音量與混音器增益各自獨立，互不相奪。", 19, INK, "500", "start")
add("</svg>")

svg = "\n".join(out)
# 清掉未用的 rotate 佔位
p = pathlib.Path("signal-flow.svg")
p.write_text(svg, encoding="utf-8")
print("wrote", p, len(svg), "chars")
