#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把兩篇釘釘 AI 紀要原文轉成手機優先的 minutes.html（單檔、無外部依賴）。
來源：~/DoubaoWork/chats/2026-12-01/new-chat-20/高雄商業學校聽記/原始資料/*_紀要AI.md
輸出：本目錄 minutes.html
"""
import html, re, pathlib, json

SRC = pathlib.Path.home() / "DoubaoWork/chats/2026-12-01/new-chat-20/高雄商業學校聽記/原始資料"
OUT = pathlib.Path(__file__).parent / "minutes.html"

DOCS = [
    dict(key="a", file="高雄商業學校學務處開會_紀要AI.md", label="① 學務處開會",
         title="雄商學務處活動籌備", meta="12/01 12:13–13:21 · 68 分 19 秒 · 9 議題",
         tid="76327569643535363931393536325f373130303936343039305f32"),
    dict(key="b", file="高雄商業學校實體場刊_紀要AI.md", label="② 實體場刊",
         title="雄商實地場勘紀要", meta="12/01 13:24–14:03 · 39 分 03 秒 · 4 議題",
         tid="76327569643535363837333733365f373130303936343039305f32"),
]

def inline(s):
    s = html.escape(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    return s

def md2html(md):
    out, in_ol, in_ul = [], False, False
    def close():
        nonlocal in_ol, in_ul
        if in_ol: out.append("</ol>"); in_ol = False
        if in_ul: out.append("</ul>"); in_ul = False
    for raw in md.splitlines():
        line = raw.rstrip()
        if not line.strip():
            close(); continue
        if line.startswith("*") and line.endswith("*") and not line.startswith("**") and len(line) > 2:
            close(); out.append(f'<p class="src">{inline(line.strip("*"))}</p>'); continue
        if line.startswith("### "):
            close(); out.append(f"<h4>{inline(line[4:])}</h4>"); continue
        if line.startswith("## "):
            close(); out.append(f"<h3>{inline(line[3:])}</h3>"); continue
        if line.startswith("# "):
            close(); out.append(f"<h2>{inline(line[2:])}</h2>"); continue
        if line.strip() == "---":
            close(); out.append('<hr>'); continue
        if line.startswith(">"):
            close(); body = line.lstrip("> ").strip()
            if body: out.append(f"<blockquote>{inline(body)}</blockquote>")
            continue
        m = re.match(r"^\s*\d+\.\s+(.*)$", line)
        if m:
            if in_ul: out.append("</ul>"); in_ul = False
            if not in_ol: out.append("<ol>"); in_ol = True
            out.append(f"<li>{inline(m.group(1))}</li>"); continue
        m = re.match(r"^\s*[-*]\s+(.*)$", line)
        if m:
            if in_ol: out.append("</ol>"); in_ol = False
            if not in_ul: out.append("<ul>"); in_ul = True
            out.append(f"<li>{inline(m.group(1))}</li>"); continue
        close(); out.append(f"<p>{inline(line.strip())}</p>")
    close()
    return "\n".join(out)

sections = []
for d in DOCS:
    md = (SRC / d["file"]).read_text(encoding="utf-8")
    body = md2html(md)
    sections.append(f'''
<article class="doc" id="doc-{d['key']}" data-key="{d['key']}" hidden>
  <div class="dmeta"><b>{d['title']}</b><span>{d['meta']}</span></div>
  <div class="dbody">{body}</div>
  <div class="dnote">原文照錄，未改一字；簡繁混用為聽記原樣。整合版見〈<a href="./briefing.html">會前資料</a>〉。</div>
</article>''')

pills = "".join(
    f'<button class="pill{" on" if i == 0 else ""}" data-go="{d["key"]}">{d["label"]}</button>'
    for i, d in enumerate(DOCS))

TPL = f'''<!DOCTYPE html>
<html lang="zh-Hant" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#12305c">
<meta name="apple-mobile-web-app-capable" content="yes">
<title>聽記原稿 · 雄商社展 12/19</title>
<style>
:root{{
  --bg:#f5f6f8; --card:#fff; --ink:#111820; --sub:#5a6672; --line:#e4e8ee;
  --brand:#12305c; --brand2:#2a6a9e; --accent:#d99a2b; --pill:#eef2f7; --pill-ink:#3b4a5c;
  --shadow:0 1px 2px rgba(16,24,40,.06),0 8px 24px rgba(16,24,40,.06);
}}
html[data-theme="dark"]{{
  --bg:#0d1218; --card:#161e27; --ink:#e9eef4; --sub:#9aa8b6; --line:#26313c;
  --brand:#0f2136; --brand2:#5d9bd0; --accent:#e6b04a; --pill:#1e2831; --pill-ink:#b8c6d4;
  --shadow:0 1px 2px rgba(0,0,0,.4),0 10px 30px rgba(0,0,0,.35);
}}
*{{box-sizing:border-box;-webkit-tap-highlight-color:transparent}}
html,body{{margin:0;padding:0}}
body{{background:var(--bg);color:var(--ink);font-size:16px;line-height:1.72;
 font-family:-apple-system,BlinkMacSystemFont,"PingFang TC","Noto Sans TC","Microsoft JhengHei",sans-serif;
 -webkit-font-smoothing:antialiased}}
.wrap{{max-width:720px;margin:0 auto;padding:0 14px 96px}}
header.top{{color:#fff;background:linear-gradient(155deg,#0d2544,#12305c 45%,#22557f 80%,#2f6f97);
 padding:calc(env(safe-area-inset-top) + 16px) 16px 16px}}
.hd-in{{max-width:720px;margin:0 auto}}
.kicker{{font-size:11px;letter-spacing:.18em;color:#a9c8e4;margin-bottom:6px}}
h1{{font-size:21px;margin:0 0 6px;font-weight:700}}
h1 small{{display:block;font-size:12px;font-weight:400;color:#c7dcee;margin-top:4px}}
.hd-meta{{display:flex;gap:8px;flex-wrap:wrap;font-size:12px;color:#d7e6f4}}
.hd-meta span{{background:rgba(255,255,255,.12);padding:2px 8px;border-radius:99px}}
.sticky{{position:sticky;top:0;z-index:9;background:var(--bg);padding:10px 0 8px;border-bottom:1px solid var(--line)}}
.pills{{display:flex;gap:8px;overflow-x:auto;scrollbar-width:none;padding-bottom:2px}}
.pills::-webkit-scrollbar{{display:none}}
.pill{{flex:0 0 auto;border:1px solid var(--line);background:var(--card);color:var(--pill-ink);
 border-radius:99px;padding:7px 14px;font-size:13.5px;font-family:inherit}}
.pill.on{{background:var(--brand);border-color:var(--brand);color:#fff;font-weight:600}}
.sbox{{display:flex;gap:8px;margin-top:8px}}
.sbox input{{flex:1;min-width:0;border:1px solid var(--line);background:var(--card);color:var(--ink);
 border-radius:12px;padding:9px 12px;font-size:14px;font-family:inherit}}
.sbox button{{border:1px solid var(--line);background:var(--card);color:var(--pill-ink);border-radius:12px;padding:0 12px;font-size:13px;font-family:inherit}}
.doc{{background:var(--card);border:1px solid var(--line);border-radius:16px;box-shadow:var(--shadow);
 padding:14px 16px;margin-top:12px}}
.dmeta{{display:flex;flex-direction:column;gap:2px;padding-bottom:10px;border-bottom:1px dashed var(--line);margin-bottom:6px}}
.dmeta b{{font-size:15px}} .dmeta span{{font-size:12.5px;color:var(--sub)}}
.dbody h2{{font-size:18px;margin:16px 0 4px}}
.dbody h3{{font-size:15.5px;margin:18px 0 6px;padding-left:9px;border-left:3px solid var(--accent)}}
.dbody h4{{font-size:14px;margin:14px 0 4px;color:var(--brand2)}}
.dbody p{{margin:6px 0;font-size:14.5px}}
.dbody blockquote{{margin:6px 0 6px 2px;padding:6px 10px;border-left:3px solid var(--line);
 background:var(--pill);border-radius:0 8px 8px 0;font-size:13.5px;color:var(--sub)}}
.dbody ul,.dbody ol{{margin:6px 0;padding-left:22px}}
.dbody li{{font-size:14.5px;margin:3px 0}}
.dbody b{{color:var(--brand2)}}
html[data-theme="dark"] .dbody b{{color:var(--accent)}}
.dbody code,.mono{{font-family:ui-monospace,Menlo,monospace;font-size:12.5px;background:var(--pill);padding:1px 5px;border-radius:5px}}
.dbody hr{{border:0;border-top:1px dashed var(--line);margin:14px 0}}
.dnote{{margin-top:14px;padding-top:10px;border-top:1px dashed var(--line);font-size:12px;color:var(--sub)}}
.dnote a{{color:var(--brand2)}}
.empty{{text-align:center;color:var(--sub);font-size:14px;padding:26px 0}}
.bottombar{{position:fixed;left:0;right:0;bottom:0;z-index:20;display:flex;justify-content:space-around;
 background:var(--card);border-top:1px solid var(--line);padding:6px 0 calc(env(safe-area-inset-bottom) + 6px)}}
.bottombar a{{flex:1;text-align:center;text-decoration:none;color:var(--sub);font-size:11px;display:flex;
 flex-direction:column;align-items:center;gap:2px}}
.bottombar a i{{font-style:normal;font-size:17px}}
.bottombar a.on{{color:var(--brand2);font-weight:600}}
</style>
</head>
<body>
<header class="top">
  <div class="hd-in">
    <div class="kicker">聽記原稿 · AI 紀要</div>
    <h1>雄商 12/19 演出<small>釘釘 AI 聽記原文 · 兩篇 · 未經改寫</small></h1>
    <div class="hd-meta"><span>① 68 分 19 秒</span><span>② 39 分 03 秒</span><span>2026-12-01 錄</span></div>
  </div>
</header>

<div class="wrap">
  <div class="sticky">
    <div class="pills" id="pills">{pills}</div>
    <div class="sbox"><input id="q" type="search" placeholder="在本篇紀要中搜尋（數字、器材、人名）"><button id="clr">清除</button></div>
  </div>
  {''.join(sections)}
  <div class="empty" id="empty" hidden>此篇無相符內容。</div>
</div>

<nav class="bottombar">
  <a href="./index.html"><i>▤</i>索引</a>
  <a href="./index.html#time"><i>◷</i>時序</a>
  <a href="./briefing.html"><i>◈</i>會前</a>
  <a href="./minutes.html" class="on"><i>▦</i>紀要</a>
  <a href="./index.html#more"><i>⋯</i>更多</a>
</nav>

<script>
const pills = document.getElementById("pills");
const docs  = [...document.querySelectorAll(".doc")];
const empty = document.getElementById("empty");
const q     = document.getElementById("q");
const KEY   = "xs-min-tab";

function show(k){{
  docs.forEach(d => d.hidden = d.dataset.key !== k);
  pills.querySelectorAll(".pill").forEach(b => b.classList.toggle("on", b.dataset.go === k));
  localStorage.setItem(KEY, k);
  empty.hidden = true;
  window.scrollTo({{top:0, behavior:"instant"}});
  filter();
}}
pills.addEventListener("click", e => {{
  const b = e.target.closest(".pill"); if (b) show(b.dataset.go);
}});

function filter(){{
  const s = q.value.trim().toLowerCase();
  const cur = docs.find(d => !d.hidden) || docs[0];
  const nodes = [...cur.querySelectorAll("h2,h3,h4,p,li,blockquote")];
  nodes.forEach(n => n.style.background = "");
  if(!s){{ empty.hidden = true; return; }}
  let hit = 0;
  nodes.forEach(n => {{
    if(n.textContent.toLowerCase().includes(s)){{
      hit++; n.style.background = "rgba(217,154,43,.18)";
    }}
  }});
  empty.hidden = hit > 0;
}}
q.addEventListener("input", filter);
document.getElementById("clr").addEventListener("click", () => {{ q.value = ""; filter(); }});

const saved = localStorage.getItem(KEY);
show(saved && docs.some(d => d.dataset.key === saved) ? saved : docs[0].dataset.key);
</script>
</body>
</html>
'''

OUT.write_text(TPL, encoding="utf-8")
print("wrote", OUT, len(TPL), "chars")
