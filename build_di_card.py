# -*- coding: utf-8 -*-
"""生成 DI 直通盒狀態卡（SVG）：兩面視圖 + 固定開關 + 訊號路徑。

撥桿口徑：撥桿所指即所選。POWER→ON 向下、LIFT→EARTH 向下、衰減→0dB 向上。
"""
import pathlib

W, H = 1800, 1450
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


def chip(x, y, w, no, text, accent=GREEN, h=54):
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fffdf7" stroke="{LINE}"/>')
    add(f'<circle cx="{x+30}" cy="{y+h/2}" r="15" fill="{accent}"/>')
    txt(x + 30, y + h / 2 + 7, no, 18, "#fff", "700")
    txt(x + 58, y + h / 2 + 8, text, 22, INK, "500", "start")


def badge(cx, cy, n, color=INK):
    add(f'<circle cx="{cx}" cy="{cy}" r="16" fill="{color}" stroke="#f6f3ec" stroke-width="2.5"/>')
    txt(cx, cy + 6, n, 17, "#fff", "700")


def toggle(cx, cy, up=True, w=26, h=60):
    """直立撥桿開關；撥桿所指即所選（up=False 表撥向下）。"""
    add(f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="11" fill="#0b0c10" stroke="#3c3d45"/>')
    ly = cy - h / 2 + 5 if up else cy + h / 2 - 31
    add(f'<rect x="{cx-9}" y="{ly}" width="18" height="26" rx="9" fill="#e2ded2" stroke="#8d8a80"/>')
    add(f'<line x1="{cx-5}" y1="{ly+8}" x2="{cx+5}" y2="{ly+8}" stroke="#b9b4a6" stroke-width="2"/>')


def xlr(cx, cy, r=56):
    add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#12131a" stroke="#4a4b54" stroke-width="3"/>')
    add(f'<circle cx="{cx}" cy="{cy}" r="{r-11}" fill="none" stroke="#33343d" stroke-width="2"/>')
    for dx, dy in ((0, -22), (-19, 14), (19, 14)):
        add(f'<circle cx="{cx+dx}" cy="{cy+dy}" r="8.5" fill="#000" stroke="#4a4b54" stroke-width="2"/>')


def jack(cx, cy, r=36):
    add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#0b0c0f" stroke="#4a4b54" stroke-width="3"/>')
    add(f'<circle cx="{cx}" cy="{cy}" r="{r-9}" fill="none" stroke="#2b2c34" stroke-width="2"/>')
    add(f'<circle cx="{cx}" cy="{cy}" r="12" fill="#000"/>')


def face(ox, oy, w=800, h=300):
    add(f'<path d="M {ox} {oy+h} L {ox} {oy+96} Q {ox+w/2} {oy-26} {ox+w} {oy+96} L {ox+w} {oy+h} Z" '
        f'fill="url(#shell)" stroke="#121317" stroke-width="3"/>')
    add(f'<path d="M {ox+16} {oy+h-14} L {ox+16} {oy+98} Q {ox+w/2} {oy-6} {ox+w-16} {oy+98} '
        f'L {ox+w-16} {oy+h-14} Z" fill="#191a1f"/>')
    for sx, sy in ((ox+40, oy+112), (ox+w-40, oy+112), (ox+40, oy+h-34), (ox+w-40, oy+h-34)):
        add(f'<circle cx="{sx}" cy="{sy}" r="9" fill="#2a2b32" stroke="#4a4b54" stroke-width="1.6"/>')
        add(f'<line x1="{sx-5}" y1="{sy}" x2="{sx+5}" y2="{sy}" stroke="#14151a" stroke-width="2"/>')


add(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
    f'font-family="{FONT}">')
add('''<defs>
<linearGradient id="shell" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#33353d"/><stop offset="0.45" stop-color="#20222a"/>
  <stop offset="1" stop-color="#121318"/>
</linearGradient>
<filter id="led" x="-200%" y="-200%" width="500%" height="500%">
  <feGaussianBlur stdDeviation="9" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
</filter>
<marker id="ar" markerWidth="10" markerHeight="10" refX="7" refY="3.2" orient="auto">
  <path d="M0,0 L7,3.2 L0,6.4 z" fill="#2b2b2b"/></marker>
</defs>''')
add(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')

txt(70, 78, "雄商社展　器材教學　樂器類", 22, GREY, "500", "start", 3)
txt(70, 138, "DI 直通盒　狀態卡", 48, INK, "700", "start", 1)
txt(70, 182, "兩面接法與固定開關：開關不動，只看藍燈。", 25, GREY, "400", "start")
add(f'<line x1="70" y1="208" x2="{W-70}" y2="208" stroke="{LINE}" stroke-width="2"/>')

# ── 甲：OUTPUT 面 ────────────────────────────────────────────────────
ax, ay, AW = 60, 262, 800
txt(ax, 246, "甲　OUTPUT 面｜輸出端", 27, INK, "700", "start")
txt(ax + AW, 246, "此面朝混音系統", 21, GREEN, "700", "end")
face(ax, ay, AW, 300)
c1, c2 = ax + AW * 0.20, ax + AW * 0.31
txt(c1, ay + 140, "POWER", 19, "#cfcbc0", "500")
txt(c2, ay + 140, "LIFT", 19, "#cfcbc0", "500")
toggle(c1, ay + 188, up=False)
toggle(c2, ay + 188, up=False)
txt(c1, ay + 268, "ON", 22, GREEN, "700")
txt(c2, ay + 268, "EARTH", 22, GREEN, "700")
badge(c1 - 36, ay + 152, "1")
badge(c2 - 36, ay + 152, "2")

xlr(ax + AW * 0.55, ay + 186)
txt(ax + AW * 0.55, ay + 118, "OUTPUT", 21, "#e7e3d8", "700")
txt(ax + AW * 0.55, ay + 288, "PIN 1 GND　PIN 2 ＋　PIN 3 －", 15, "#9d9a90", "400")
badge(ax + AW * 0.55 + 72, ay + 150, "3")

bx, bw = ax + AW * 0.76, 118
add(f'<rect x="{bx}" y="{ay+132}" width="{bw}" height="128" rx="10" fill="#101116" stroke="#3c3d45" stroke-width="2"/>')
add(f'<circle cx="{bx+bw-30}" cy="{ay+196}" r="11" fill="#6d6b64" stroke="#26272e" stroke-width="2"/>')
add(f'<rect x="{bx+16}" y="{ay+150}" width="{bw-52}" height="6" rx="3" fill="#2a2b32"/>')
txt(ax + AW * 0.84, ay + 120, "9V BATTERY", 16, "#cfcbc0", "500")
badge(bx - 14, ay + 146, "4")

chip(ax, 606, AW, "1", "POWER 撥向 ON（向下）：9V 電池供電，勿切 OFF", GREEN)
chip(ax, 672, AW, "2", "LIFT 撥向 EARTH（向下）：接地抑哼，勿切 LIFT", GREEN)
chip(ax, 738, AW, "3", "OUTPUT 出 XLR 平衡訊號，接混音系統", INK)
chip(ax, 804, AW, "4", "9V 電池倉：換電池時不動他鈕", GREY)

# ── 乙：INPUT 面 ─────────────────────────────────────────────────────
bx0 = 940
txt(bx0, 246, "乙　INPUT 面｜輸入端", 27, INK, "700", "start")
txt(bx0 + AW, 246, "此面朝樂器與音箱", 21, GREEN, "700", "end")
face(bx0, ay, AW, 300)
pcx = bx0 + AW * 0.14
toggle(pcx, ay + 186, up=True, w=22, h=58)
txt(pcx + 26, ay + 154, "0dB", 21, GREEN, "700", "start")
txt(pcx + 26, ay + 226, "20dB", 19, "#7f7c73", "500", "start")
badge(pcx - 32, ay + 148, "1")

jack(bx0 + AW * 0.33, ay + 190)
txt(bx0 + AW * 0.33, ay + 130, "INPUT", 21, "#e7e3d8", "700")
badge(bx0 + AW * 0.33, ay + 246, "2")

jack(bx0 + AW * 0.62, ay + 190)
txt(bx0 + AW * 0.62, ay + 130, "LINK", 21, "#e7e3d8", "700")
badge(bx0 + AW * 0.62, ay + 246, "3")

txt(bx0 + AW * 0.48, ay + 100, "UNBALANCED", 17, "#9d9a90", "500", "middle", 2)

ledx, ledy = bx0 + AW * 0.85, ay + 196
add(f'<circle cx="{ledx}" cy="{ledy}" r="20" fill="none" stroke="#2b2c33" stroke-width="2"/>')
add(f'<circle cx="{ledx}" cy="{ledy}" r="10" fill="{BLUE}" filter="url(#led)"/>')
txt(ledx, ay + 150, "POWER", 16, "#cfcbc0", "500")
txt(ledx, ay + 250, "恆亮", 18, BLUE, "700")
badge(ledx - 36, ay + 172, "4")

chip(bx0, 606, AW, "1", "衰減撥向 0dB：勿切 20dB（音量會掉）", GREEN)
chip(bx0, 672, AW, "2", "樂器接 INPUT：吉他／貝斯 6.3mm TS", INK)
chip(bx0, 738, AW, "3", "LINK 接音箱：與 INPUT 同一訊號直通", INK)
chip(bx0, 804, AW, "4", "藍燈恆亮＝供電正常；不亮先查電池", BLUE)

# ── 訊號路徑 ─────────────────────────────────────────────────────────
add(f'<line x1="70" y1="900" x2="{W-70}" y2="900" stroke="{LINE}" stroke-width="2"/>')
txt(70, 944, "訊號路徑　一路進、二路出", 27, INK, "700", "start")

y0 = 986
add(f'<rect x="70" y="{y0}" width="{W-140}" height="196" rx="14" fill="#fffdf7" stroke="{LINE}"/>')


def box(x, y, w, h, s, size=22, fill="#f1ede1", stroke=LINE):
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{fill}" stroke="{stroke}" stroke-width="1.8"/>')
    txt(x + w / 2, y + h / 2 + size * 0.35, s, size, INK, "600")


def arrow(x1, x2, y, label):
    add(f'<line x1="{x1}" y1="{y}" x2="{x2-16}" y2="{y}" stroke="{INK}" stroke-width="2.4" marker-end="url(#ar)"/>')
    txt((x1 + x2) / 2, y - 12, label, 17, GREY, "500")


ry = y0 + 52
box(100, ry - 26, 190, 52, "樂器")
arrow(292, 400, ry, "TS 6.3mm")
box(400, ry - 30, 240, 60, "DI　INPUT ⇒ LINK", 21)
arrow(642, 750, ry, "TS 6.3mm")
box(750, ry - 26, 190, 52, "音箱")

ry2 = y0 + 132
txt(100, ry2 + 8, "另自 DI 之 OUTPUT 引出：", 21, INK, "500", "start")
box(420, ry2 - 26, 210, 52, "OUTPUT")
arrow(632, 740, ry2, "XLR 平衡")
box(740, ry2 - 26, 330, 52, "混音系統（聲卡／混音器）", 21)

# ── 三條鐵律 ─────────────────────────────────────────────────────────
txt(70, 1236, "三條鐵律", 27, INK, "700", "start")
laws = [("一", "POWER ＝ ON，LIFT ＝ EARTH", "二鈕撥定即不再動"),
        ("二", "衰減 ＝ 0dB", "換團、換琴皆不切 20dB"),
        ("三", "藍燈恆亮", "不亮即無電，先查 9V 電池與插頭")]
lx = 70
for n, main, sub in laws:
    wbox = 540
    add(f'<rect x="{lx}" y="1266" width="{wbox}" height="82" rx="10" fill="#fffdf7" stroke="{LINE}"/>')
    add(f'<circle cx="{lx+28}" cy="1296" r="15" fill="{INK}"/>')
    txt(lx + 28, 1302, n, 17, "#fff", "700")
    txt(lx + 54, 1296, main, 22, INK, "700", "start")
    txt(lx + 54, 1326, sub, 16, GREY, "400", "start")
    lx += wbox + 26

add(f'<line x1="70" y1="1378" x2="{W-70}" y2="1378" stroke="{LINE}" stroke-width="1.5"/>')
add('</svg>')

svg = "\n".join(out)
p = pathlib.Path("di-state-card.svg")
p.write_text(svg, encoding="utf-8")
print("wrote", p, len(svg), "chars")
