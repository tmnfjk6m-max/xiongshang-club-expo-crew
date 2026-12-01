# -*- coding: utf-8 -*-
"""生成爵士鼓鼓件拆分圖兩張：Ａ 俯視、Ｂ 平視微俯；各附八組清單。

兩圖同座標系（1cm＝4.2px，地板 y=770）、同編號，可並讀而不並排。
"""
import pathlib

K = 4.2
FLOOR = 770
T = 0.30

METAL = "#7c7a70"
INK = "#2b2b2b"
HEAD = "#f5f3ee"
SHELL = "#e8e4d9"
HOOP = "#e2ddd0"
RIM = "#bdb8ac"
BRASS = "#eadca8"
BRASS_D = "#8a7333"
MUTED = "#9a9487"
ON_SHELL = "#4a463e"

GROUPS = [
    ("1", "鼓椅", "×1", "", "鼓手座（在大鼓後）"),
    ("2", "小鼓＋小鼓架", "×1", "", "主唱左前"),
    ("3", "Hi-Hat＋Hi-Hat 架", "×1", "", "最左"),
    ("4", "17 吋銅鈸＋鈸架", "×1", "廠商帶", "左前上"),
    ("5", "大鼓＋中音鼓", "×2", "一組", "鼓心，Tom 1・2"),
    ("6", "18 吋銅鈸＋鈸架", "×1", "自備", "右前上"),
    ("7", "19 吋銅鈸＋鈸架", "×1", "廠商帶", "右側"),
    ("8", "Low Tom（落地鼓）＋架", "×1", "", "右中"),
]


def Y(cm):
    return FLOOR - cm * K


def badge(x, y, n, r=15):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#111" stroke="#fff" stroke-width="2.5"/>'
            f'<text x="{x}" y="{y + 5.5}" text-anchor="middle" font-size="{r + 1}" '
            f'font-weight="700" fill="#fff">{n}</text>')


def tripod(x, top_y, spread=46, collar=44, wid=4.4):
    g = [f'<line x1="{x}" y1="{top_y}" x2="{x}" y2="{FLOOR}" stroke="{METAL}" stroke-width="{wid + 1}"/>']
    cy = Y(collar)
    g.append(f'<line x1="{x}" y1="{cy}" x2="{x - spread}" y2="{FLOOR}" stroke="{METAL}" stroke-width="{wid}"/>')
    g.append(f'<line x1="{x}" y1="{cy}" x2="{x + spread}" y2="{FLOOR}" stroke="{METAL}" stroke-width="{wid}"/>')
    g.append(f'<line x1="{x}" y1="{cy}" x2="{x + 7}" y2="{FLOOR}" stroke="{METAL}" stroke-width="{wid * 0.8}" '
             f'stroke-dasharray="6 5" opacity="0.5"/>')
    for fx in (x - spread, x + spread):
        g.append(f'<line x1="{fx - 7}" y1="{FLOOR}" x2="{fx + 7}" y2="{FLOOR}" stroke="{METAL}" stroke-width="5"/>')
    g.append(f'<rect x="{x - 6}" y="{cy - 5}" width="12" height="12" rx="2" fill="{METAL}"/>')
    return "".join(g)


def cymbal(cx, cy, rx, label, rot=0, ry=None):
    ry = ry if ry else max(8, rx * 0.11)
    return (f'<g transform="rotate({rot} {cx} {cy})">'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry:.1f}" fill="{BRASS}" fill-opacity="0.85" '
            f'stroke="{BRASS_D}" stroke-width="2.6"/>'
            f'<ellipse cx="{cx}" cy="{cy + ry * 0.25:.1f}" rx="{rx * 0.17:.0f}" ry="{ry * 0.9:.1f}" '
            f'fill="{BRASS_D}" fill-opacity="0.8"/>'
            f'<text x="{cx}" y="{cy - ry - 9}" text-anchor="middle" font-size="12.5" '
            f'fill="{BRASS_D}">{label}</text></g>')


def cymbal_top(cx, cy, r, label):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{BRASS}" fill-opacity="0.6" '
            f'stroke="{BRASS_D}" stroke-width="3.2"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r * 0.16:.0f}" fill="{BRASS_D}" fill-opacity="0.75"/>'
            f'<text x="{cx}" y="{cy + r * 0.55:.0f}" text-anchor="middle" font-size="12.5" '
            f'fill="{BRASS_D}">{label}</text>')


def drum(cx, cy, r, depth, name, size):
    ry = r * T
    return "".join([
        f'<path d="M {cx - r} {cy} L {cx - r} {cy + depth} '
        f'A {r} {ry:.1f} 0 0 0 {cx + r} {cy + depth} L {cx + r} {cy} Z" '
        f'fill="{SHELL}" stroke="{INK}" stroke-width="3"/>',
        f'<path d="M {cx - r + 5} {cy + 8} L {cx - r + 5} {cy + depth - 4}" stroke="#d6d1c4" stroke-width="4"/>',
        f'<path d="M {cx - r} {cy + depth - 9:.0f} A {r} {ry:.1f} 0 0 0 {cx + r} {cy + depth - 9:.0f}" '
        f'stroke="{RIM}" stroke-width="4" fill="none"/>',
        f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{ry:.1f}" fill="{HOOP}" stroke="{INK}" stroke-width="3"/>',
        f'<ellipse cx="{cx}" cy="{cy + 3}" rx="{r * 0.9:.0f}" ry="{ry * 0.86:.1f}" fill="{HEAD}" '
        f'stroke="{RIM}" stroke-width="1.8"/>',
        f'<text x="{cx}" y="{cy + depth * 0.68:.0f}" text-anchor="middle" font-size="11.5" '
        f'font-weight="600" fill="{ON_SHELL}">{name}<tspan font-weight="400" fill="{MUTED}">　{size}</tspan></text>'])


def bass(cx, cy, r):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{HOOP}" stroke="{INK}" stroke-width="4"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r - 11}" fill="{HEAD}" stroke="{RIM}" stroke-width="2.6"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r - 30}" fill="none" stroke="#d5d0c4" stroke-width="1.6"/>'
            f'<text x="{cx}" y="{cy + 5}" text-anchor="middle" font-size="13" fill="#6b665c">大鼓 22″</text>')


def list_block(x, y, w, cols=2, col_w=0, pos_dx=214, note_dx=336, row_h=28, fs=13):
    """八組清單；cols=1 單欄八列，cols=2 雙欄各四列。"""
    rows = 8 if cols == 1 else 4
    g = [f'<rect x="{x}" y="{y}" width="{w}" height="{42 + row_h * rows}" rx="14" fill="#ffffff" stroke="#e2ddd1"/>',
         f'<text x="{x + 24}" y="{y + 30}" font-size="14" font-weight="700" fill="#1b1b1b">分組清單</text>',
         f'<text x="{x + w - 20}" y="{y + 30}" text-anchor="end" font-size="11.5" fill="#a4541b">'
         f'「自備」＝社團自備；「廠商帶」＝音響廠商隨器材帶</text>']
    for i, (n, name, qty, note, pos) in enumerate(GROUPS):
        col = 0 if (cols == 1 or i < 4) else 1
        cx = x + 26 + col * col_w
        cy = y + 62 + (i % rows) * row_h
        g.append(badge(cx + 11, cy - 5, n, r=11))
        g.append(f'<text x="{cx + 32}" y="{cy}" font-size="{fs}" fill="#2b2b2b">{name}'
                 f'<tspan fill="#6b665c">　{qty}</tspan></text>')
        g.append(f'<text x="{cx + pos_dx}" y="{cy}" font-size="{fs - 1.5}" fill="{MUTED}">{pos}</text>')
        if note:
            g.append(f'<text x="{cx + note_dx}" y="{cy}" font-size="{fs - 1.5}" fill="#a4541b">{note}</text>')
    return "".join(g)


def wrap(body, w, h):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" '
            f'style="max-width:{w}px;height:auto;display:block;margin:10px auto;'
            f"font-family:-apple-system,'PingFang TC','Noto Sans TC',sans-serif\">"
            f'<rect width="{w}" height="{h}" fill="#fbfaf7"/>' + body + '</svg>')


# ─────────────── Ａ・俯視 ───────────────
def build_plan():
    W, H = 780, 948
    s = ['<text x="30" y="46" font-size="23" font-weight="700" fill="#1b1b1b">爵士鼓鼓件拆分（Ａ・俯視）</text>',
         '<text x="30" y="72" font-size="12.5" fill="#6b665c">自上而下｜圖下方為舞台前沿，鼓手背向觀眾；號碼對應下表</text>',
         '<line x1="40" y1="640" x2="740" y2="640" stroke="#cbc5b8" stroke-width="2" stroke-dasharray="9 7"/>',
         '<text x="734" y="626" text-anchor="end" font-size="12" fill="#9a9487">舞台前沿／觀眾</text>']
    s.append('<g transform="translate(0,-16)">')
    s.append(cymbal_top(158, 250, 64, '17″'))
    s.append(badge(158, 172, "4"))
    s.append(cymbal_top(150, 392, 44, 'HH'))
    s.append(badge(84, 392, "3"))
    s.append(f'<circle cx="262" cy="470" r="52" fill="{HEAD}" stroke="{INK}" stroke-width="3.2"/>'
             f'<circle cx="262" cy="470" r="43" fill="none" stroke="{RIM}" stroke-width="2"/>'
             f'<text x="262" y="475" text-anchor="middle" font-size="13" fill="#6b665c">小鼓</text>')
    s.append(badge(196, 470, "2"))
    s.append(f'<rect x="322" y="388" width="188" height="152" rx="26" fill="{HEAD}" stroke="{INK}" stroke-width="3.2"/>'
             f'<circle cx="416" cy="464" r="33" fill="none" stroke="{RIM}" stroke-width="2"/>'
             f'<text x="416" y="469" text-anchor="middle" font-size="13" fill="#6b665c">大鼓</text>')
    s.append(f'<circle cx="372" cy="336" r="42" fill="{HEAD}" stroke="{INK}" stroke-width="3.2"/>'
             f'<text x="372" y="341" text-anchor="middle" font-size="12.5" fill="#6b665c">T1</text>')
    s.append(f'<circle cx="472" cy="336" r="42" fill="{HEAD}" stroke="{INK}" stroke-width="3.2"/>'
             f'<text x="472" y="341" text-anchor="middle" font-size="12.5" fill="#6b665c">T2</text>')
    s.append(badge(306, 388, "5"))
    s.append(cymbal_top(614, 244, 64, '18″'))
    s.append(badge(614, 158, "6"))
    s.append(cymbal_top(664, 398, 66, '19″'))
    s.append(badge(590, 398, "7"))
    s.append(f'<circle cx="536" cy="500" r="56" fill="{HEAD}" stroke="{INK}" stroke-width="3.2"/>'
             f'<circle cx="536" cy="500" r="46" fill="none" stroke="{RIM}" stroke-width="2"/>'
             f'<text x="536" y="505" text-anchor="middle" font-size="12" fill="#6b665c">Low Tom</text>')
    s.append(badge(608, 500, "8"))
    s.append(f'<circle cx="390" cy="576" r="34" fill="#ddd8cc" stroke="{INK}" stroke-width="3.2"/>'
             f'<circle cx="390" cy="576" r="15" fill="none" stroke="{RIM}" stroke-width="2"/>'
             f'<text x="390" y="581" text-anchor="middle" font-size="12" fill="#6b665c">椅</text>')
    s.append(badge(330, 576, "1"))
    s.append("</g>")
    s.append(list_block(30, 660, 720, cols=1, pos_dx=240, note_dx=376, row_h=27, fs=13))
    return wrap("".join(s), W, H)


# ─────────────── Ｂ・平視微俯 ───────────────
def build_elev():
    W, H = 1000, 1000
    s = ['<text x="32" y="46" font-size="23" font-weight="700" fill="#1b1b1b">爵士鼓鼓件拆分（Ｂ・平視微俯）</text>',
         '<text x="32" y="72" font-size="12.5" fill="#6b665c">觀眾視角｜鼓皮朝上，鼓框與鼓名俱見；架身、鈸架、Hi-Hat 架皆實繪</text>',
         '<text x="32" y="92" font-size="11.5" fill="#a9a396">三腳架＝立管＋前二腳，腳端短橫線為膠墊；虛線者在大鼓之後（被遮）；號碼對應下表</text>',
         f'<line x1="24" y1="{FLOOR}" x2="976" y2="{FLOOR}" stroke="#c9c3b6" stroke-width="3"/>',
         f'<line x1="24" y1="{FLOOR + 24}" x2="976" y2="{FLOOR + 24}" stroke="#dcd6c9" '
         f'stroke-width="1.5" stroke-dasharray="8 6"/>',
         f'<text x="972" y="{FLOOR + 18}" text-anchor="end" font-size="12" fill="#9a9487">舞台前沿／觀眾方向 ↓</text>']

    hh = 162
    s.append(tripod(hh, Y(93), spread=50))
    s.append(f'<line x1="{hh}" y1="{Y(93)}" x2="{hh}" y2="{Y(104)}" stroke="{METAL}" stroke-width="3.4"/>')
    s.append(f'<line x1="{hh - 7}" y1="{Y(100)}" x2="{hh + 7}" y2="{Y(100)}" stroke="{METAL}" stroke-width="3"/>')
    s.append(f'<path d="M {hh - 84} {FLOOR} L {hh - 30} {Y(7)} L {hh - 6} {Y(7)} L {hh - 52} {FLOOR} Z" '
             f'fill="#d3cdc0" stroke="{INK}" stroke-width="2.2"/>')
    s.append(cymbal(hh, Y(93), 78, "", ry=9))
    s.append(cymbal(hh, Y(96.5), 78, "Hi-Hat 14″", ry=9))

    c4 = 288
    s.append(tripod(c4 + 14, Y(62), spread=46))
    s.append(f'<line x1="{c4 + 14}" y1="{Y(62)}" x2="{c4}" y2="{Y(127)}" stroke="{METAL}" stroke-width="4.4"/>')
    s.append(f'<circle cx="{c4 + 14}" cy="{Y(62)}" r="6" fill="{METAL}"/>')
    s.append(cymbal(c4, Y(128), 99, "17″", rot=-6))

    snx, sny, snr, snd = 352, Y(62), 75, 59
    s.append(tripod(snx, sny + snd, spread=44, wid=4.6))
    s.append(f'<line x1="{snx}" y1="{sny + snd}" x2="{snx - 40}" y2="{sny + snd - 22}" stroke="{METAL}" stroke-width="4"/>')
    s.append(f'<line x1="{snx}" y1="{sny + snd}" x2="{snx + 40}" y2="{sny + snd - 22}" stroke="{METAL}" stroke-width="4"/>')
    s.append(drum(snx, sny, snr, snd, "小鼓", "14″"))

    gx, gy = 500, Y(60)
    s.append(f'<g opacity="0.4">'
             f'<line x1="{gx}" y1="{gy}" x2="{gx - 44}" y2="{FLOOR}" stroke="{METAL}" stroke-width="4" stroke-dasharray="7 6"/>'
             f'<line x1="{gx}" y1="{gy}" x2="{gx + 44}" y2="{FLOOR}" stroke="{METAL}" stroke-width="4" stroke-dasharray="7 6"/>'
             f'<line x1="{gx}" y1="{gy}" x2="{gx + 6}" y2="{FLOOR}" stroke="{METAL}" stroke-width="3.4" stroke-dasharray="7 6"/>'
             f'<ellipse cx="{gx}" cy="{gy}" rx="44" ry="10" fill="#ddd8cc" stroke="{INK}" stroke-width="2.6" stroke-dasharray="7 5"/>'
             f'<ellipse cx="{gx}" cy="{gy - 8}" rx="30" ry="7" fill="none" stroke="{MUTED}" stroke-width="2"/>'
             f'</g>')

    bx, br, by = 500, 118, Y(28)
    s.append(f'<line x1="{bx - 76}" y1="{Y(20)}" x2="{bx - 118}" y2="{FLOOR}" stroke="{METAL}" stroke-width="5.5"/>')
    s.append(f'<line x1="{bx + 76}" y1="{Y(20)}" x2="{bx + 118}" y2="{FLOOR}" stroke="{METAL}" stroke-width="5.5"/>')
    s.append(f'<line x1="{bx - 125}" y1="{FLOOR}" x2="{bx - 111}" y2="{FLOOR}" stroke="{METAL}" stroke-width="6"/>')
    s.append(f'<line x1="{bx + 111}" y1="{FLOOR}" x2="{bx + 125}" y2="{FLOOR}" stroke="{METAL}" stroke-width="6"/>')
    s.append(bass(bx, by, br))
    s.append(f'<line x1="{bx}" y1="{by - br + 10}" x2="{bx}" y2="{Y(72)}" stroke="{METAL}" stroke-width="5.5"/>')
    s.append(f'<line x1="{bx}" y1="{Y(76)}" x2="452" y2="{Y(88)}" stroke="{METAL}" stroke-width="4.6"/>')
    s.append(f'<line x1="{bx}" y1="{Y(72)}" x2="600" y2="{Y(86)}" stroke="{METAL}" stroke-width="4.6"/>')
    s.append(drum(450, Y(92), 54, 34, "T1", "10″"))
    s.append(drum(602, Y(96), 64, 38, "T2", "12″"))

    lx, lr, lhd, ly = 706, 85, 67, Y(66)
    s.append(f'<line x1="{lx - 62}" y1="{ly + lhd - 12}" x2="{lx - 96}" y2="{FLOOR}" stroke="{METAL}" stroke-width="4.4"/>')
    s.append(f'<line x1="{lx + 62}" y1="{ly + lhd - 12}" x2="{lx + 96}" y2="{FLOOR}" stroke="{METAL}" stroke-width="4.4"/>')
    s.append(f'<line x1="{lx + 20}" y1="{ly + lhd}" x2="{lx + 30}" y2="{FLOOR}" stroke="{METAL}" stroke-width="4" '
             f'stroke-dasharray="6 5" opacity="0.55"/>')
    s.append(drum(lx, ly, lr, lhd, "Low Tom", "16″"))

    c6 = 776
    s.append(tripod(c6 - 12, Y(72), spread=48))
    s.append(f'<line x1="{c6 - 12}" y1="{Y(72)}" x2="{c6}" y2="{Y(135)}" stroke="{METAL}" stroke-width="4.4"/>')
    s.append(f'<circle cx="{c6 - 12}" cy="{Y(72)}" r="6" fill="{METAL}"/>')
    s.append(cymbal(c6, Y(136), 104, "18″", rot=5))

    c7 = 866
    s.append(tripod(c7 + 10, Y(70), spread=44))
    s.append(f'<line x1="{c7 + 10}" y1="{Y(70)}" x2="{c7}" y2="{Y(107)}" stroke="{METAL}" stroke-width="4.4"/>')
    s.append(f'<circle cx="{c7 + 10}" cy="{Y(70)}" r="6" fill="{METAL}"/>')
    s.append(cymbal(c7, Y(108), 110, "19″", rot=2, ry=11))

    s.append(badge(556, Y(60), "1"))
    s.append(badge(258, Y(66), "2"))
    s.append(badge(72, Y(101), "3"))
    s.append(badge(288, Y(142), "4"))
    s.append(badge(426, Y(17), "5"))
    s.append(badge(776, Y(152), "6"))
    s.append(badge(908, Y(134), "7"))
    s.append(badge(800, Y(34), "8"))
    s.append(list_block(24, 818, 952, cols=2, col_w=452, pos_dx=238, note_dx=354, fs=13))
    return wrap("".join(s), W, H)


pathlib.Path("drum-plan.svg").write_text(build_plan(), encoding="utf-8")
pathlib.Path("drum-elev.svg").write_text(build_elev(), encoding="utf-8")
print("ok")
