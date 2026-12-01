# -*- coding: utf-8 -*-
"""把非方形 SVG 包成方形畫布，借 qlmanage 出圖（qlmanage 僅出方形），再裁去襯底。"""
import re, subprocess, sys, tempfile, pathlib
from PIL import Image

def render(svg_path, out_path, target_w=1600):
    src = pathlib.Path(svg_path).read_text(encoding="utf-8")
    m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', src)
    W, H = float(m.group(1)), float(m.group(2))
    body = re.sub(r'^.*?<svg[^>]*>', '', src, flags=re.S)
    body = body[:body.rfind('</svg>')]
    S = max(W, H)
    dx, dy = (S - W) / 2, (S - H) / 2
    wrapper = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}" width="{S}" height="{S}">'
               f'<rect width="{S}" height="{S}" fill="#ffffff"/>'
               f'<svg x="{dx}" y="{dy}" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{body}</svg></svg>')
    tmpd = pathlib.Path(tempfile.mkdtemp())
    tmp_svg = tmpd / "wrap.svg"
    tmp_svg.write_text(wrapper, encoding="utf-8")
    subprocess.run(["qlmanage", "-t", "-s", str(int(S * 2)), "-o", str(tmpd), str(tmp_svg)],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    png = next(tmpd.glob("*.png"))
    im = Image.open(png).convert("RGB")
    w, h = im.size
    scale = w / S
    box = (round(dx * scale), round(dy * scale), round((dx + W) * scale), round((dy + H) * scale))
    im.crop(box).save(out_path, optimize=True)
    print(out_path, Image.open(out_path).size)

if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2])
