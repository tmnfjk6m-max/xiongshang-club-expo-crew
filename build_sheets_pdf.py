# -*- coding: utf-8 -*-
"""自 build_handbook.py 取兩表，出 A4 橫式 PDF：彩排表、正式節目。"""
import ast
import pathlib
import re

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph,
                                Spacer, Table, TableStyle)

HERE = pathlib.Path(__file__).parent
pdfmetrics.registerFont(TTFont("CN", "/Library/Fonts/Arial Unicode.ttf"))

INK = colors.HexColor("#1b2026")
SUB = colors.HexColor("#5a6672")
LINE = colors.HexColor("#d8dee6")
HEAD = colors.HexColor("#12305c")
ZEBRA = colors.HexColor("#f2f5f9")

TITLE = ParagraphStyle("t", fontName="CN", fontSize=19, leading=24, textColor=INK)
SUBT = ParagraphStyle("s", fontName="CN", fontSize=9.5, leading=14, textColor=SUB)
TH = ParagraphStyle("th", fontName="CN", fontSize=9, leading=12, textColor=colors.white)
TD = ParagraphStyle("td", fontName="CN", fontSize=9.2, leading=13, textColor=INK)
TDB = ParagraphStyle("tdb", fontName="CN", fontSize=9.2, leading=13, textColor=INK)


def load():
    src = (HERE / "build_handbook.py").read_text(encoding="utf-8")
    data = {}
    for name in ("REHEARSAL", "SHOW"):
        i = src.index(f"{name} = [")
        j = src.index("\n]\n", i) + 2
        data[name] = ast.literal_eval(src[i + len(name) + 3: j])
    return data["REHEARSAL"], data["SHOW"]


def clean(s):
    s = str(s).replace("<br>", "／").replace("<br/>", "／")
    s = re.sub(r"<[^>]+>", "", s)
    return s.replace("<", "").replace(">", "").strip("／ ")


def build(path, title, sub, head, rows, widths, head_note, note, zebra_from=1):
    doc = BaseDocTemplate(str(path), pagesize=landscape(A4),
                          leftMargin=14 * mm, rightMargin=14 * mm,
                          topMargin=13 * mm, bottomMargin=14 * mm,
                          title=title, author="雄商社展")
    W, H = landscape(A4)
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="f")

    def deco(canv, d):
        canv.saveState()
        canv.setFont("CN", 8)
        canv.setFillColor(SUB)
        canv.drawString(doc.leftMargin, H - 9 * mm, "雄商社展 12/19 演出　幕後人員工作手冊")
        canv.drawRightString(W - doc.rightMargin, H - 9 * mm, head_note)
        canv.setStrokeColor(LINE)
        canv.line(doc.leftMargin, 10.5 * mm, W - doc.rightMargin, 10.5 * mm)
        canv.drawString(doc.leftMargin, 7 * mm, "v3.1 · 2026-12-01 版")
        canv.drawRightString(W - doc.rightMargin, 7 * mm, "第 %d 頁" % canv.getPageNumber())
        canv.restoreState()

    doc.addPageTemplates([PageTemplate(id="p", frames=[frame], onPage=deco)])

    story = [Paragraph(title, TITLE), Spacer(1, 3), Paragraph(sub, SUBT), Spacer(1, 8)]
    data = [[Paragraph(h, TH) for h in head]]
    for r in rows:
        data.append([Paragraph(clean(c), TD) for c in r])
    t = Table(data, colWidths=widths, repeatRows=1)
    style = [
        ("BACKGROUND", (0, 0), (-1, 0), HEAD),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, LINE),
        ("BOX", (0, 0), (-1, -1), 0.6, LINE),
        ("LINEAFTER", (0, 0), (-2, 0), 0.4, colors.HexColor("#33557f")),
    ]
    for i in range(zebra_from, len(data)):
        if (i - zebra_from) % 2 == 1:
            style.append(("BACKGROUND", (0, i), (-1, i), ZEBRA))
    t.setStyle(TableStyle(style))
    story += [t, Spacer(1, 8), Paragraph(note, SUBT)]
    doc.build(story)
    print("wrote", path, path.stat().st_size, "bytes")


def main():
    reh, show = load()
    total_w = landscape(A4)[0] - 28 * mm
    build(HERE / "rehearsal-sheet.pdf", "彩排表　07:45–09:25",
          "七團依序過場，每團時長為硬線；8:09–8:24 為布樂器十五分窗口（詳見舞台頁）。",
          ["時段", "分", "團隊／段落", "備註"],
          [(r[0], r[1], r[2], r[3]) for r in reh],
          [92, 32, 132, total_w - 92 - 32 - 132 - 16],
          "彩排表 · 07:45 開彩、09:25 停彩",
          "列印版 v3.1；線上版見 handbook.html#reh，布樂器十五分步驟見 stage.html。改動以站台為準。")

    build(HERE / "show-sheet.pdf", "正式節目　09:30–11:29",
          "十三段，含兩次換場與一次中場；換場以 20–50 秒計，撤收詳見舞台頁。",
          ["時間", "分", "段落", "人", "備註"],
          [(r[0], r[1], r[2], r[3], r[4]) for r in show],
          [96, 30, 118, 34, total_w - 96 - 30 - 118 - 34 - 16],
          "正式節目 · 09:30–11:29",
          "列印版 v3.1；線上版見 handbook.html#show，換場與撤收步驟見 stage.html#teardown。改動以站台為準。")


if __name__ == "__main__":
    main()
