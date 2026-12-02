#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""雄商社展 12/19｜幕後人員工作手冊（單檔、手機優先）
資料：交接_雄商社展節目單_2026-12-01_v1.md（v1.1 節目流程）＋兩場聽記
輸出：handbook.html
"""
import html, pathlib

OUT = pathlib.Path(__file__).parent / "handbook.html"

REHEARSAL = [
    ("6:30", "—", "音響公司抵達現場", "—"),
    ("6:30–7:45", "75", "裝機", "完成即開彩"),
    ("7:45–7:50", "5", "雄商康輔", "音檔 9:10；台下留空間、音量大"),
    ("7:50–7:53", "3", "雄商熱舞", "音檔 7:36"),
    ("7:53–7:56", "3", "雄中熱舞", "音檔 4:52"),
    ("7:56–7:59", "3", "瑞祥熱舞", "音檔 2:25；麥 1；畢遞麥給社長"),
    ("7:59–8:04", "5", "雄商韓舞", "音檔 9:30"),
    ("8:04–8:09", "5", "雄商街文", "音檔 12:49；無線手握麥克風 3（至多）；外置效果器插件，需提前安裝"),
    ("8:09–8:24", "15", "工作人員布置樂器設備", "鼓組、kb、吉他／貝斯音箱、譜架麥架<br><a class=\"il\" href=\"./handbook.html#stage\">小幫手換檔手冊（舞台頁）</a>"),
    ("8:24–8:34", "10", "雄商民吉", "無線手握麥克風 1（主唱）、吉他音箱 2（與前鎮共用）、導線"),
    ("8:34–8:44", "10", "前鎮吉他", "無線手握麥克風 2（主唱＋1）、導線 2、吉他音箱 2（沿用民吉）、木箱鼓收音麥克風 1"),
    ("8:44–8:54", "10", "瑞祥熱音", "無線手握麥克風 2（至多：主唱＋1）、吉他音箱 2、貝斯音箱 1、kb 音箱 1、kb 1、鼓 1、譜架 1（自備）、麥架 1、kb 架 1"),
    ("8:54–9:04", "10", "雄商熱音", "無線手握麥克風 2（至多：主唱＋1）、吉他音箱 2、貝斯音箱 1、kb 音箱 1、kb 1、鼓 1、麥架 2、譜架 1（自備）、kb 架 1"),
    ("9:04–9:25", "21", "緩衝", "補彩、清台、開場試音"),
    ("9:25", "—", "停止彩排", "紙本原註 9:15，本版改 9:25"),
    ("9:30", "—", "正式開始", "—"),
]

SHOW = [
    ("09:30–09:35", "5", "開場", "—", "—"),
    ("09:35–09:50", "15", "雄商熱音", "6", "〈傾雨〉〈背叛〉〈我活著〉；<b>已定</b>（原〈偷偷愛〉〈想去海邊〉〈倔強〉作廢）"),
    ("", "", "撤除所有樂器", "—", '<a class="il" href="./handbook.html#teardown">小幫手撤場要點（舞台頁）</a>'),
    ("09:50–10:05", "15", "瑞祥熱音", "9", "〈安平之光〉〈牆一根〉〈不夜城〉"),
    ("10:05–10:13", "8", "雄商熱舞", "14", "四首合計 7:36"),
    ("10:13–10:18", "5", "雄中熱舞", "7", "音檔 4:52"),
    ("10:18–10:31", "13", "雄商街文", "4", "五首合計 12:49（含外校 2 人）"),
    ("10:31–10:41", "10", "中場", "—", "小幫手安裝兩個吉他音箱。接上 DI box"),
    ("10:41–10:51", "10", "雄商民吉", "4", "〈你到底在選擇什麼〉〈遇見〉"),
    ("10:51–11:01", "10", "前鎮吉他", "6", "〈不該〉〈相愛就是說了 100 次對不起〉"),
    ("11:01–11:04", "3", "瑞祥熱舞", "5", "音檔 2:25"),
    ("11:04–11:14", "10", "雄商康輔", "21", "三首合計 9:10"),
    ("11:14–11:24", "10", "雄商韓舞", "41", "五首合計 9:30"),
    ("11:24–11:29", "5", "謝幕", "—", "—"),
]

PENDING = []

def rows(data, cols):
    out = []
    for r in data:
        tds = "".join(f"<td>{c if ('<a ' in str(c) or '<br' in str(c)) else html.escape(str(c))}</td>" for c in r)
        out.append(f"<tr>{tds}</tr>")
    th = "".join(f"<th>{c}</th>" for c in cols)
    return f"<table><thead><tr>{th}</tr></thead><tbody>{''.join(out)}</tbody></table>"

timeline = [
    ("06:30", "音響公司進場", "開後台門、引導卸貨；電源優先接後台"),
    ("07:30", "一簽", "彩排前 15 分；未簽即通報副召"),
    ("07:45", "裝機畢・開彩", "康輔先走；台下留空間、音量加大"),
    ("08:09–08:24", "布樂器", "15 分硬窗口：鼓、kb、吉他／貝斯音箱、譜架麥架"),
    ("09:00", "二簽", "與熱音彩排衝突，待決改 8:50"),
    ("09:04–09:25", "緩衝", "補彩、清台、開場試音"),
    ("09:25", "停彩硬線", "口令由總召一人下達"),
    ("09:30", "開演", "開場 5 分，接雄商熱音"),
    ("11:24–11:29", "謝幕・收", "收工三步：拔音源→主音箱→DI 線"),
]

tl = "".join(
    f'<div class="ev"><div class="t">{t}</div><div class="c"><h4>{h}</h4><p>{d}</p></div></div>'
    for t, h, d in timeline)

pend = "".join(
    f'<label class="todo"><input type="checkbox" data-k="{i}"><span><b>{tag}</b>　{html.escape(txt)}'
    f'<i class="src">{src}</i></span></label>'
    for i, (tag, txt, src) in enumerate(PENDING))
pend_note = '<div class="note">標〔單〕者出節目單 v1.1，標〔聽〕者出兩場聽記；重複者已併。</div>' if PENDING else ''
if not pend:
    pend = '<div class="note" style="margin:8px 0">現無待決。原列十項已依旨撤去，存檔見版本 v1.6。</div>'

TPL = f'''<!DOCTYPE html>
<html lang="zh-Hant" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#12305c">
<meta name="apple-mobile-web-app-capable" content="yes">
<title>幕後人員工作手冊 · 雄商社展 12/19</title>
<style>
:root{{--bg:#f5f6f8;--card:#fff;--ink:#111820;--sub:#5a6672;--line:#e4e8ee;--brand:#12305c;--brand2:#2a6a9e;
 --accent:#d99a2b;--warn:#b8452f;--pill:#eef2f7;--pill-ink:#3b4a5c;--shadow:0 1px 2px rgba(16,24,40,.06),0 8px 24px rgba(16,24,40,.06)}}
html[data-theme="dark"]{{--bg:#0d1218;--card:#161e27;--ink:#e9eef4;--sub:#9aa8b6;--line:#26313c;--brand:#0f2136;
 --brand2:#5d9bd0;--accent:#e6b04a;--warn:#e07a5f;--pill:#1e2831;--pill-ink:#b8c6d4;
 --shadow:0 1px 2px rgba(0,0,0,.4),0 10px 30px rgba(0,0,0,.35)}}
*{{box-sizing:border-box;-webkit-tap-highlight-color:transparent}}
html,body{{margin:0;padding:0}}
body{{background:var(--bg);color:var(--ink);font-size:16px;line-height:1.7;
 font-family:-apple-system,BlinkMacSystemFont,"PingFang TC","Noto Sans TC","Microsoft JhengHei",sans-serif;-webkit-font-smoothing:antialiased}}
.wrap{{max-width:720px;margin:0 auto;padding:0 14px 96px}}
.drumfig{{margin:4px 0 14px}}
.drumfig svg{{width:100%!important;height:auto!important;max-width:100%!important}}

header.top{{color:#fff;background:linear-gradient(155deg,#0d2544,#12305c 45%,#22557f 80%,#2f6f97);padding:calc(env(safe-area-inset-top) + 16px) 16px 16px}}
.hd-in{{max-width:720px;margin:0 auto}}
.kicker{{font-size:11px;letter-spacing:.18em;color:#a9c8e4;margin-bottom:6px}}
h1{{font-size:21px;margin:0 0 6px}} h1 small{{display:block;font-size:12px;font-weight:400;color:#c7dcee;margin-top:4px}}
.hd-meta{{display:flex;gap:8px;flex-wrap:wrap;font-size:12px;color:#d7e6f4}}
.hd-meta span{{background:rgba(255,255,255,.12);padding:2px 8px;border-radius:99px}}
.sticky{{position:sticky;top:0;z-index:9;background:var(--bg);padding:10px 0 8px;border-bottom:1px solid var(--line)}}
.pills{{display:flex;gap:8px;overflow-x:auto;scrollbar-width:none}}
.pills::-webkit-scrollbar{{display:none}}
.pill{{flex:0 0 auto;border:1px solid var(--line);background:var(--card);color:var(--pill-ink);border-radius:99px;
 padding:7px 14px;font-size:13.5px;font-family:inherit}}
.pill.on{{background:var(--brand);border-color:var(--brand);color:#fff;font-weight:600}}
.panel{{background:var(--card);border:1px solid var(--line);border-radius:16px;box-shadow:var(--shadow);padding:14px 16px;margin-top:12px}}
.panel h2{{font-size:15px;margin:0 0 8px;display:flex;align-items:center;gap:8px}}
.panel h2 em{{font-style:normal;font-size:11px;font-weight:400;color:var(--sub);background:var(--pill);padding:1px 7px;border-radius:99px}}
.tl{{display:flex;flex-direction:column;gap:2px}}
.ev{{display:grid;grid-template-columns:74px 1fr;gap:10px;padding:9px 0;border-top:1px dashed var(--line)}}
.ev:first-child{{border-top:0}}
.ev .t{{font-family:ui-monospace,Menlo,monospace;font-size:12px;color:var(--brand2);padding-top:2px}}
.ev h4{{margin:0;font-size:14.5px}} .ev p{{margin:2px 0 0;font-size:13px;color:var(--sub)}}
.tw{{overflow-x:auto;-webkit-overflow-scrolling:touch;margin:0 -4px}}
table.narrow{{min-width:0}}
table{{border-collapse:collapse;width:100%;font-size:13px;min-width:520px}}
th,td{{border-bottom:1px solid var(--line);padding:7px 8px;text-align:left;vertical-align:top}}
th{{background:var(--pill);color:var(--pill-ink);font-weight:600;font-size:12px;position:sticky;top:0}}
tbody tr:nth-child(even){{background:rgba(42,106,158,.04)}}
td:first-child{{font-family:ui-monospace,Menlo,monospace;font-size:12px;white-space:nowrap;color:var(--brand2)}}
a.il{{color:var(--brand2);font-weight:600;text-decoration:underline;text-underline-offset:2px}}
html[data-theme="dark"] a.il{{color:var(--accent)}}
.todo{{display:flex;gap:9px;align-items:flex-start;padding:9px 0;border-bottom:1px dashed var(--line);font-size:14px}}
.todo:last-child{{border-bottom:0}}
.todo input{{width:19px;height:19px;margin-top:2px;flex:0 0 auto;accent-color:var(--brand2)}}
.todo b{{color:var(--brand2);font-size:13px}}
.todo .src{{font-style:normal;font-size:10px;border:1px solid var(--line);border-radius:5px;padding:0 4px;margin-left:6px;color:var(--sub);vertical-align:1px}}
.todo input:checked + span{{color:var(--sub);text-decoration:line-through}}
.prog{{font-size:12px;color:var(--sub);margin-bottom:6px}}
.steps{{list-style:none;margin:6px 0 0;padding:0;counter-reset:s}}
.steps li{{counter-increment:s;display:flex;gap:8px;align-items:flex-start;padding:11px 0;border-top:1px dashed var(--line)}}
.steps li:first-child{{border-top:0;padding-top:4px}}
.steps li::before{{content:counter(s);flex:0 0 auto;width:22px;height:22px;border-radius:50%;background:var(--brand);color:#fff;
 font-size:12px;font-weight:700;line-height:22px;text-align:center;font-family:ui-monospace,Menlo,monospace;margin-top:1px}}
.steps label{{display:flex;gap:8px;align-items:flex-start;cursor:pointer;flex:1}}
.steps input{{width:20px;height:20px;margin:2px 0 0;flex:0 0 auto;accent-color:var(--brand2)}}
.steps span{{font-size:14px;line-height:1.6}}
.steps b{{color:var(--brand2)}}
.steps code{{font-family:ui-monospace,Menlo,monospace;font-size:12.5px;background:var(--pill);padding:0 4px;border-radius:4px}}
.steps input:checked ~ span{{color:var(--sub);text-decoration:line-through}}
.note{{font-size:12px;color:var(--sub);margin-top:10px;padding-top:8px;border-top:1px dashed var(--line)}}
.chips{{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}}
.chips span{{font-size:12px;background:var(--pill);color:var(--pill-ink);border-radius:8px;padding:3px 9px}}
.alert{{border-left:3px solid var(--warn);background:var(--pill);border-radius:0 8px 8px 0;padding:8px 11px;font-size:13.5px;margin:8px 0}}
.alert b{{color:var(--warn)}}
.fig{{margin:0}}
.fig img{{width:100%;height:auto;display:block;border:1px solid var(--line);border-radius:12px;background:#fff}}
.fig video{{width:100%;height:auto;display:block;border:1px solid var(--line);border-radius:12px;background:#000}}
.vid .vcap{{font-size:12px;color:var(--sub);margin-top:7px;line-height:1.6}}
.vone{{margin:12px 0 0}}
.vone figcaption{{font-size:12px;color:var(--sub);margin-top:6px;line-height:1.6}}
.fig figcaption{{font-size:12px;color:var(--sub);margin-top:7px;line-height:1.6}}
.bottombar{{position:fixed;left:0;right:0;bottom:0;z-index:20;display:flex;background:var(--card);border-top:1px solid var(--line);
 padding:6px 0 calc(env(safe-area-inset-bottom) + 6px)}}
.bottombar a{{flex:1;text-align:center;text-decoration:none;color:var(--sub);font-size:11px;display:flex;flex-direction:column;align-items:center;gap:2px}}
.bottombar a i{{font-style:normal;font-size:17px}} .bottombar a.on{{color:var(--brand2);font-weight:600}}
a.jump{{display:block;text-decoration:none;color:inherit}}
a.jump b{{color:var(--brand2)}}
.dl{{display:inline-flex;align-items:center;gap:6px;margin:10px 8px 2px 0;padding:7px 14px;border:1px solid var(--line);border-radius:99px;background:var(--card);color:var(--brand2);text-decoration:none;font-size:12.5px;font-weight:600}}
.dl:hover{{border-color:var(--brand2)}}
</style>
</head>
<body>
<header class="top">
  <div class="hd-in">
    <div class="kicker">幕後人員工作手冊 · CREW HANDBOOK</div>
    <h1>雄商社展 12/19 演出<small>v1.1 節目流程 · 兩場聽記 · 現場一頁打通</small></h1>
    <div class="hd-meta"><span>06:30 進場</span><span>07:45 開彩</span><span>09:25 停彩</span><span>09:30 開演</span><span>11:29 收</span></div>
  </div>
</header>

<div class="wrap">
  <div class="sticky">
    <div class="pills" id="pills">
      <button class="pill on" data-go="day">今日節奏</button>
      <button class="pill" data-go="reh">彩排表</button>
      <button class="pill" data-go="show">正式節目</button>
      <button class="pill" data-go="eq">器材與麥</button>
      <button class="pill" data-go="stage">舞台</button>
      <button class="pill" data-go="fix">應急</button>
      <button class="pill" data-go="todo">待決</button>
    </div>
  </div>

  <section class="view" data-v="day">
    <div class="panel"><h2>今日節奏<em>一頁</em></h2><div class="tl">{tl}</div>
      <div class="note">時間從 v1.1 口徑；正式演出十三段未動。停彩與否，只聽總召一人。<br><b>與聽記之差</b>：12/01 會議原定 07:50 開排、09:25 收；節目單 v1.1 改 7:45 開彩、9:25 停彩，本站從 v1.1。06:30 進場則兩處一致。</div>
    </div>
    <div class="panel"><h2>三條硬線<em>不可退</em></h2>
      <div class="alert"><b>09:25 停彩</b>——紙本原註 9:15，已改。9:04 起即緩衝。</div>
      <div class="alert"><b>09:30 開演</b>——開場 5 分，逾時自後段吸收。</div>
      <div class="alert"><b>11:29 收</b>——謝幕 5 分，收工三步：拔音源→主音箱→DI 線。</div>
    </div>
    <div class="panel"><h2>另三頁<em>細查</em></h2>
      <a class="jump" href="./briefing.html"><b>會前資料 →</b><p style="margin:2px 0 0;font-size:13px;color:var(--sub)">關鍵數字、兩日時程、聽記復取法</p></a>
      <a class="jump" href="./minutes.html" style="margin-top:8px"><b>聽記原稿 →</b><p style="margin:2px 0 0;font-size:13px;color:var(--sub)">兩篇 AI 紀要全文，可搜尋</p></a>
      <a class="jump" href="./index.html"><b>崗位索引 →</b><p style="margin:2px 0 0;font-size:13px;color:var(--sub)">31 崗位、可即時指派</p></a>
    </div>
  </section>

  <section class="view" data-v="reh" hidden>
    <div class="panel"><h2>彩排流程<em>7:45–9:04</em></h2>
      <div class="tw">{rows(REHEARSAL, ["時間","分","內容","備註"])}</div>
      <div class="note">8:09–8:24 為布樂器硬窗口；此段一亂，後段全亂。步驟與配置已移入<a class="il" href="./handbook.html#stage">「舞台」頁〈彩排換檔時間〉</a>。</div>
      <a class="dl" href="./rehearsal-sheet.pdf" download>⤓ 下載彩排表 PDF</a><span style="font-size:12px;color:var(--sub)">A4 橫式・一頁・可列印</span>
    </div>

    <div class="panel" id="setup">
      <h2>全體待辦清單<em id="setprog">0 / 7 · 樂團布置小幫手</em></h2>
      <div class="prog">依號次做，不跳步；勾選存於本機。八分鐘內全畢，逾時回報舞台總監。</div>
      <ol class="steps">
        <li><label><input type="checkbox" data-k="s1"><span><b>鼓件定位</b>——所有爵士鼓件置於<b>舞台中央</b>（貼背板），鼓面朝觀眾席；<b>鼓後不置音箱</b>。</span></label></li>
        <li><label><input type="checkbox" data-k="s2"><span><b>音箱就位</b>——對應音箱各歸其位：鋼琴、吉他一在左，吉他二、低音吉他在右；<b>一台對一樂手</b>，音箱朝樂手，不作左右對稱之裝飾擺法。</span></label></li>
        <li><label><input type="checkbox" data-k="s3"><span><b>一箱一 DI</b>——逐台核對：<b>每個音箱都有自己的 DI box</b>，四台音箱即四個 DI，不共用、不串接；DI 貼團名標。</span></label></li>
        <li><label><input type="checkbox" data-k="s4"><span><b>LINK → 音箱</b>——DI 之 <code>LINK</code> 接口以 <b>6.3 mm</b> 導線接音箱 <code>INPUT</code>；直通、不再放大。</span></label></li>
        <li><label><input type="checkbox" data-k="s5"><span><b>OUT → 平衡</b>——DI 之 <code>OUT</code> 接口以 <b>XLR</b> 接混音系統對應之平衡輸入，一軌一路，音量交由混音器增益。</span></label></li>
        <li><label><input type="checkbox" data-k="s6"><span><b>INPUT ← 樂器</b>——DI 之 <code>INPUT</code> 以 <b>6.3 mm</b> 接樂器：吉他、貝斯取樂器自身輸出，鍵盤取延音踏板 <code>OUTPUT</code>。</span></label></li>
        <li><label><input type="checkbox" data-k="s7"><span><b>多孔插座</b>——分<b>兩前兩後</b>置於台上：前緣左右各一、後緣左右各一；線貼地綁固，不橫越台前通道。</span></label></li>
      </ol>
      <div class="alert"><b>三條鐵律</b>——POWER＝ON、LIFT＝EARTH、衰減＝0dB；撥定即不再動，換場換琴亦不切 20dB。</div>
      <div class="alert"><b>LINK 只出不入</b>——音箱端訊號萬不可回灌 DI；藍燈不亮，先查 9V 電池與插頭。</div>
      <div class="note">此單為 8:09–8:24 布樂器窗口而設，與<a class="il" href="./stage.html#install">舞台頁〈彩排換檔時間〉</a>同一口徑；DI 兩面接法見<a class="il" href="./stage.html#route">〈訊號走向〉</a>。</div>
    </div>
  </section>

  <section class="view" data-v="show" hidden>
    <div class="panel"><h2>正式演出<em>13 段</em></h2>
      <div class="tw">{rows(SHOW, ["時間","分","節目","人數","曲目／備註"])}</div>
      <div class="note">節目名以紙本為準；「街文／街舞」「熱舞」寫法待統一。</div>
      <a class="dl" href="./show-sheet.pdf" download>⤓ 下載正式節目 PDF</a><span style="font-size:12px;color:var(--sub)">A4 橫式・一頁・可列印</span>
    </div>
  </section>

  <section class="view" data-v="eq" hidden>
    <div class="panel"><h2>無線麥 8 支<em>貼標・共用</em></h2>
      <div class="chips"><span>主持一</span><span>主持二</span><span>來賓一</span><span>來賓二</span><span>唱歌一</span><span>唱歌二</span><span>唱歌三</span><span>唱歌四</span></div>
      <div class="note">機身貼標，用者照標取用。舞蹈團多不發麥；瑞祥熱舞麥 1，畢即遞社長。</div>
      <div class="note"><b>麥不疊加，共用</b>——全場只此 8 支，無「備用」一支；逐團以主唱一支為準（前鎮吉他、瑞祥、雄商熱音至多 2 支，雄商街文至多 3 支），其餘和聲、樂手不入無線麥池。唱畢即遞下一團。</div>
      <div class="note"><b>唱歌麥故障</b>——由音控判定，確認故障即以<b>來賓麥</b>（來賓一／二）頂替；不另設備用麥。</div>
      <div class="note"><b>麥克風使用須知</b>——握麥開關、貼麥位置、Gate 與壓縮、六條現場提醒，A5 單面一頁；貼麥與音控組上工前各看一遍。</div>
      <a class="dl" href="./mic-guide-a5-v28.pdf" download>⤓ 下載麥克風使用須知 PDF</a><span style="font-size:12px;color:var(--sub)">A5 單面・v2.8・可列印</span>
      <figure class="fig">
        <a href="./mic-guide-a5-v28.png" target="_blank" rel="noopener"><img src="./mic-guide-a5-v28.png" alt="麥克風使用須知 A5 單面 v2.8：手握麥開關與貼麥位置、Gate 與壓縮示意、六條現場提醒"></a>
        <figcaption>全頁預覽（A5 單面 v2.8）。<b>點圖可開原圖放大</b>，字小者可逕下載 PDF 列印。</figcaption>
      </figure>
    </div>
    <div class="panel"><h2>樂器類器材<em>逐團</em></h2>
      <div class="tw"><table><thead><tr><th>團</th><th>需求</th></tr></thead><tbody>
        <tr><td>雄商民吉</td><td>無線手握麥克風 1（主唱）、吉他音箱 2（與前鎮共用）、導線</td></tr>
        <tr><td>前鎮吉他</td><td>無線手握麥克風 2（主唱＋1）、導線 2、吉他音箱 2（沿用民吉）、木箱鼓收音麥克風 1</td></tr>
        <tr><td>瑞祥熱音</td><td>無線手握麥克風 2（至多：主唱＋1）、吉他音箱 2、貝斯音箱 1、kb 音箱 1、kb 1、鼓 1、譜架 1（自備）、麥架 1、kb 架 1</td></tr>
        <tr><td>雄商熱音</td><td>無線手握麥克風 2（至多：主唱＋1）、吉他音箱 2、貝斯音箱 1、kb 音箱 1、kb 1、鼓 1、麥架 2、譜架 1（自備）、kb 架 1</td></tr>
        <tr><td>雄商街文</td><td>無線手握麥克風 3（至多）、外置效果器插件（需提前安裝）</td></tr>
      </tbody></table></div>
      <div class="note">資料來自彩排備註欄；正式演出同此配置。<b>麥以主唱一支為準，惟前鎮吉他、瑞祥、雄商熱音至多 2 支、雄商街文至多 3 支</b>；同場同時佔用、不累加；唱歌麥故障由音控判定後以來賓麥替代，不作各團備份之用。</div>
    </div>
    <div class="panel"><h2>訊號與供電<em>兩張圖</em></h2>
      <p style="font-size:13.5px;margin:4px 0">樂器 → DI Box（一進二出）：一路主系統、一路樂手音箱。<br>
      無線麥：手握麥克風 → 接收器 → 聲卡 → 電腦；電腦 3.5 mm 輸出 → 混音器。</p>
      <p style="font-size:13.5px;margin:4px 0">供電：4 條插座，後台 1、前台 1 為主；鍵盤電源與踏板用原廠件。</p>
      <div class="note">DI 三孔：輸入（樂器）、輸出（系統）、連接（樂手音箱）。詳見<a class="il" href="./stage.html#route">舞台頁〈訊號走向〉</a>。</div>
    </div>
  </section>

  <section class="view" data-v="stage" hidden>
    <div class="panel"><h2>舞台配置<em>定稿 v5</em></h2>
      <figure class="fig">
        <a href="./stage-plan.png" target="_blank" rel="noopener"><img src="./stage-plan.png" alt="雄商社展舞台配置圖：爵士鼓置背板正中，鋼琴居最左、低音吉他居最右，四台音箱分指樂手，前緣左右監聽朝內，鼓手腳下另置監聽"></a>
        <figcaption>平面示意，非比例尺。鼓組面朝觀眾席、鼓手亦面向觀眾；下緣為觀眾席（↓ 方向）。定稿 v5；<b>點圖可開原圖放大</b>。</figcaption>
      </figure>
      <div class="note"><b>勿據圖量距</b>：舊稿 v3 圖上「8M／12M」為模型臆造，已廢；實際間距俟 12/19 現場以場地為準。</div>
      <div class="note"><b>待決</b>：鼓組外框（似鼓台圍欄）是否去除，尚待老闆與音響公司定。</div>
    </div>
    <div class="panel"><h2>七句話定位<em>照喊即可</em></h2>
      <div class="tw"><table class="narrow"><thead><tr><th>位置</th><th>放什麼 · 朝向</th></tr></thead><tbody>
        <tr><td>最後正中，貼背板</td><td>爵士鼓／鼓面朝觀眾席；<b>鼓後不置音箱</b></td></tr>
        <tr><td>面對舞台之最左</td><td>鋼琴／側對觀眾；音箱一台在琴側，朝樂手</td></tr>
        <tr><td>面對舞台之左，中偏左</td><td>吉他一／音箱一台，朝樂手</td></tr>
        <tr><td>面對舞台之右，中偏右</td><td>吉他二／音箱一台，朝樂手</td></tr>
        <tr><td>面對舞台之最右</td><td>低音吉他／音箱一台，朝樂手</td></tr>
        <tr><td>前緣左、右各一</td><td>監聽 2 顆／箭頭朝內，對樂手</td></tr>
        <tr><td>鼓手面向舞台之右側腳下</td><td>鼓手監聽 1 顆／朝鼓手</td></tr>
      </tbody></table></div>
      <div class="note">左右皆<b>以樂手面向觀眾之方向為準</b>，與紙本一致。</div>
    </div>
    <div class="panel"><h2>音箱與監聽<em>四台＋三顆</em></h2>
      <p style="font-size:13.5px;margin:4px 0">音箱四台：左路二（鋼琴、吉他一）、右路二（吉他二、低音吉他）；<b>一台對一樂手</b>，不作左右對稱之裝飾擺法。</p>
      <p style="font-size:13.5px;margin:4px 0">監聽三顆：前緣左右各一（朝內）、鼓手腳下又一（朝鼓手）。<b>鼓手最易聽不見自己</b>，此顆不可省。</p>
      <div class="alert"><b>鼓後不留音箱</b>——凡圖上有音箱置於鼓組之後者，皆錯；回聲與低頻會糊成一團。</div>
    </div>
    <div class="panel"><h2>DI 直通盒<em>兩面接法</em></h2>
      <figure class="fig">
        <a href="./di-state-card.png" target="_blank" rel="noopener"><img src="./di-state-card.png" alt="DI 直通盒狀態卡：甲面 OUTPUT——POWER 撥 ON、LIFT 撥 EARTH、XLR 出混音系統；乙面 INPUT——衰減 0dB、樂器入 INPUT、LINK 直通音箱、藍燈恆亮"></a>
        <figcaption>甲面朝混音系統、乙面朝樂器與音箱。口徑：<b>撥桿所指即所選</b>——POWER 向下 ON、LIFT 向下 EARTH、衰減向上 0dB；<b>點圖可開原圖放大</b>。</figcaption>
      </figure>
      <p style="font-size:13.5px;margin:4px 0">一路進、二路出：樂器 → INPUT，LINK 直通音箱；另由 OUTPUT 出 XLR 平衡訊號至混音系統。</p>
      <div class="alert"><b>三條鐵律</b>：POWER＝ON、LIFT＝EARTH、衰減＝0dB——二鈕撥定即不再動；換場、換琴皆不切 20dB；藍燈不亮先查 9V 電池與插頭。</div>
    </div>
    <div class="panel" id="route"><h2>訊號走向<em>一進二出 · 樂器→DI→音箱＋混音</em></h2>
      <figure class="fig">
        <a href="./signal-flow.svg" target="_blank" rel="noopener"><img src="./signal-flow.svg" alt="訊號走向圖：樂器以 6.3 mm 導線入 DI 乙面 INPUT，乙面 LINK 直通樂手音箱 Input，甲面 OUTPUT 出 XLR 平衡訊號入混音系統一軌，再經主系統送觀眾"></a>
        <figcaption>一條線進、兩條線出。<b>樂手聽音箱、觀眾聽主系統</b>，兩路同源；<b>點圖可開原圖放大</b>。</figcaption>
      </figure>
      <p style="font-size:13.5px;margin:4px 0">① <b>樂器 Output → 乙面 INPUT</b>（6.3 mm）：吉他、貝斯取樂器自身輸出；鍵盤取延音踏板 Output。</p>
      <p style="font-size:13.5px;margin:4px 0">② <b>乙面 LINK → 樂手音箱 Input</b>（6.3 mm）：直通、不再放大；<b>樂手以此聽自己</b>，音箱音量只作用於台上。</p>
      <p style="font-size:13.5px;margin:4px 0">③ <b>甲面 OUTPUT → 混音系統一軌</b>（XLR 平衡）：音量由混音器增益決定，<b>與音箱互不相奪</b>。</p>
      <div class="alert"><b>LINK 只出不入</b>——音箱端訊號萬不可回灌 DI；XLR 一路直入混音器，不繞經音箱。</div>
      <div class="fig vid">
        __ROUTE_VIDEO__
        <p class="vcap">三段示範隨片走：先看第一段，再看第二段、第三段；合之即一進二出全路。</p>
      </div>
    </div>
    <div class="panel" id="install"><h2>彩排換檔時間<em>15 分窗口 · 小幫手</em></h2>
      <div class="tl">
        <div class="ev"><div class="t">0–1 分</div><div class="c"><h4>清台定位</h4><p>爵士鼓置<b>最後正中、貼背板</b>，<b>鼓後不置音箱</b>；吉他一置<b>面對舞台之左</b>、吉他二置<b>面對舞台之右</b>；鋼琴置<b>最左</b>、低音貝斯置<b>最右</b>（皆以面向舞台為準）。舞台前緣左右各置監聽 1 顆；鼓手面向舞台<b>右側腳下另置監聽 1 顆</b>。</p></div></div>
        <div class="ev"><div class="t">1–7 分</div><div class="c"><h4>鼓組</h4><p>主體先落、再上通鼓、最後鈸；四人協作，一人抓兩把位。18 吋鈸由鼓手自備，確認已帶。</p></div></div>
        <div class="ev"><div class="t">7–9 分</div><div class="c"><h4>鍵盤</h4><p>X 架展開→琴上架→延音踏板僅 Output 接 DI；電源用原廠件。</p></div></div>
        <div class="ev"><div class="t">9–12 分</div><div class="c"><h4>吉他／貝斯音箱</h4><p>就位後朝樂手，留出監聽角度；木吉他與電吉他共用者，DI 先行換接。</p></div></div>
        <div class="ev"><div class="t">12–14 分</div><div class="c"><h4>譜架與麥架</h4><p>依該團需求單配置；麥架先立、後調高度，線材沿架身綁固。</p></div></div>
        <div class="ev"><div class="t">14–15 分</div><div class="c"><h4>收尾</h4><p>走線貼地、DI 貼團名標；空出台前通道，回報舞台總監「就緒」。</p></div></div>
      </div>
      <div class="note">此序依 12/01 聽記與 8/24 起彩時限擬，未經實地演練；8/18 預訓時按此跑一次再定稿。</div>
      <div class="alert"><b>趕不上就不硬撐</b>——逾 8:24 未就緒，回報舞台總監，由總召決定縮該團彩排或順延。</div>

      
    </div>
    <div class="panel"><h2>鼓件拆分<em>八組・撤收反序</em></h2>
      <p style="font-size:13.5px;margin:4px 0">撤收自 ⑧ 落地鼓起、至 ① 鼓椅止；鈸先卸、鼓後移。兩人一組、一人抓兩把位，鼓主體另需二人抬。</p>
      <div class="drumfig">{{DRUM_PLAN}}</div>
      <div class="drumfig">{{DRUM_ELEV}}</div>
      <div class="note">銅鈸分屬：④ 17″、⑦ 19″ 暨鈸架由<b>廠商</b>隨器材帶；⑥ 18″ 由<b>學生自備</b>。餘鼓件由音響音控組布置，收工按此八組逆序撤。</div>
    </div>
    <div class="panel" id="teardown"><h2>換場步驟<em>樂器類 · 小幫手</em></h2>
      <p style="font-size:13.5px;margin:4px 0">① 先拔樂器端 input（約 12 條）② DI 與音箱連接線拆離 ③ DI 移至舞台後，保留總線 ④ 鼓組至少 4 人：一人抓兩把位、一人翻鼓、兩人抬主體。</p>
      <div class="note">要壓到 5 分，須 6 人預訓；否則按 15–20 分計。</div>
    </div>
    <div class="panel"><h2>與換檔之呼應<em>0–1 分</em></h2>
      <p style="font-size:13.5px;margin:4px 0">清台定位一步即在於此：<b>先鼓、後琴、再吉他</b>，一台音箱對一位樂手，最後補前緣監聽。<a class="il" href="./handbook.html#stage">本頁〈彩排換檔時間〉↑</a></p>
    </div>
  </section>

  <section class="view" data-v="fix" hidden>
    <div class="panel"><h2>應急<em>四則</em></h2>
      <div class="alert"><b>樂器沒聲</b>——先以有線麥測系統，再查樂器；吉他拾音孔壞，改骨傳導貼片。要求表演者到場前先自檢接口。</div>
      <div class="alert"><b>換場超時</b>——20–50 秒內完成，做不到即回報總召；砍曲、併曲由總召一人宣布，其他人不對社團講。</div>
      <div class="alert"><b>布幕與空間</b>——已定採 <b>ㄇ 字型桁架</b>架高布幕，原「貓字／口字」二案作廢；布幕不落地，後方淨空。桁架進場先驗水平與腳座固定。</div>
      <div class="alert"><b>音檔斷</b>——雲端與 LINE 雙備份，現場電腦各存一份；斷則切備份，不重開整場。</div>
    </div>
  </section>

  <section class="view" data-v="todo" hidden>
    <div class="panel"><h2>待決<em id="prog">0 / {len(PENDING)}</em></h2>
      <div class="prog">勾選存於本機；現場收斂後回報總召。</div>
      {pend}
      {pend_note}
    </div>
  </section>
</div>

<nav class="bottombar">
  <a href="./index.html"><i>▤</i>索引</a>
  <a href="./index.html#time"><i>◷</i>時序</a>
  <a href="./handbook.html" class="on"><i>✦</i>手冊</a>
  <a href="./handbook.html#stage"><i>▣</i>舞台</a>
  <a href="./minutes.html"><i>▦</i>紀要</a>
  <a href="./index.html#more"><i>⋯</i>更多</a>
</nav>

<script>
const pills = document.getElementById("pills");
const views = [...document.querySelectorAll(".view")];
const KEY = "xs-hb-view";
function show(k){{
  views.forEach(v => v.hidden = v.dataset.v !== k);
  pills.querySelectorAll(".pill").forEach(b => b.classList.toggle("on", b.dataset.go === k));
  localStorage.setItem(KEY, k);
  window.scrollTo({{top:0, behavior:"instant"}});
}}
pills.addEventListener("click", e => {{ const b = e.target.closest(".pill"); if(b) show(b.dataset.go); }});
const first = localStorage.getItem(KEY);
const hash = location.hash.replace("#", "");
function goAnchor(id){{
  const el = document.getElementById(id);
  if(!el) return false;
  const sec = el.closest("section.view");
  if(sec) show(sec.dataset.v);
  el.scrollIntoView({{block:"start"}});
  return true;
}}
if (hash && views.some(v => v.dataset.v === hash)) {{
  show(hash);
  window.scrollTo({{top:0, behavior:"instant"}});
}} else if (hash && goAnchor(hash)) {{
}} else {{
  show("day");
}}

/* 待決勾選 */
const boxes = [...document.querySelectorAll(".todo input")];
const prog = document.getElementById("prog");
const done = JSON.parse(localStorage.getItem("xs-hb-todo") || "[]");
function paint(){{
  const n = boxes.filter(b => b.checked).length;
  if(prog) prog.textContent = n + " / " + boxes.length;
}}
boxes.forEach(b => {{
  if(done.includes(b.dataset.k)) b.checked = true;
  b.addEventListener("change", () => {{
    const cur = boxes.filter(x => x.checked).map(x => x.dataset.k);
    localStorage.setItem("xs-hb-todo", JSON.stringify(cur));
    paint();
  }});
}});
paint();

/* 布置待辦（彩排表頁） */
const sboxes = [...document.querySelectorAll(".steps input")];
const sprog = document.getElementById("setprog");
const sdone = JSON.parse(localStorage.getItem("xs-hb-setup") || "[]");
function spaint(){{
  const n = sboxes.filter(b => b.checked).length;
  if(sprog) sprog.textContent = n + " / " + sboxes.length + " · 樂團布置小幫手";
}}
sboxes.forEach(b => {{
  if(sdone.includes(b.dataset.k)) b.checked = true;
  b.addEventListener("change", () => {{
    localStorage.setItem("xs-hb-setup", JSON.stringify(sboxes.filter(x => x.checked).map(x => x.dataset.k)));
    spaint();
  }});
}});
spaint();

/* 同頁錨點：不重載，直接切頁並捲動 */
document.addEventListener("click", e => {{
  const a = e.target.closest("a.il");
  if (!a) return;
  const u = new URL(a.href);
  if (u.pathname !== location.pathname) return;
  e.preventDefault();
  const h = u.hash.slice(1);
  goAnchor(h);
  history.replaceState(null, "", "#" + h);
}});

/* 主題 */
if(localStorage.getItem("xs-theme") === "dark") document.documentElement.dataset.theme = "dark";
</script>
</body>
</html>
'''

# ── 舞台獨立成頁 ─────────────────────────────────────────────
VIDEOS = [
    ("media/route-step1.mp4", "第一段", "XLR 出混音系統——對應上圖 ③"),
    ("media/route-step2.mp4", "第二段", "LINK 直通音箱、INPUT 接樂器——對應上圖 ②①"),
    ("media/route-step3.mp4", "第三段", "6.3 mm 導線先入 DIBOX INPUT，另一端再接吉他 Output——對應上圖 ①"),
]


def _video_block(path, tag, note):
    if (OUT.parent / path).exists():
        poster = path.rsplit(".", 1)[0] + ".jpg"
        poster_attr = f' poster="./{poster}"' if (OUT.parent / poster).exists() else ""
        return ('<figure class="vone"><video controls preload="metadata" playsinline' + poster_attr + '>'
                f'<source src="./{path}" type="video/mp4">'
                f'您的瀏覽器不支援內嵌影片，<a href="./{path}">點此下載</a>。</video>'
                f'<figcaption><b>{tag}</b>　{note}</figcaption></figure>')
    return (f'<figure class="vone"><div class="note"><b>{tag}待補</b>——{note}</div></figure>')


_route_video = "".join(_video_block(*v) for v in VIDEOS)
TPL = TPL.replace("__ROUTE_VIDEO__", _route_video)

_i = TPL.index('  <section class="view" data-v="stage" hidden>')
_j = TPL.index('  <section class="view" data-v="fix" hidden>')
_stage_raw = TPL[_i:_j]
TPL = TPL[:_i] + TPL[_j:]
_stage_inner = _stage_raw.split("\n", 1)[1].rsplit("</section>", 1)[0].rstrip()

TPL = TPL.replace('<button class="pill" data-go="stage">舞台</button>',
                  '<a class="pill" href="./stage.html">舞台 ↗</a>')
TPL = TPL.replace('./handbook.html#stage"', './stage.html"')
TPL = TPL.replace('./handbook.html#teardown"', './stage.html#teardown"')

TPL = TPL.replace("</style>", ".pills a.pill{text-decoration:none;display:inline-flex;align-items:center;justify-content:center}\n</style>", 1)
CSS = TPL[TPL.index("<style>"): TPL.index("</style>") + 8]

_PILLS = ('<a class="pill" href="./handbook.html#day">今日節奏</a>'
          '<a class="pill" href="./handbook.html#reh">彩排表</a>'
          '<a class="pill" href="./handbook.html#show">正式節目</a>'
          '<a class="pill" href="./handbook.html#eq">器材與麥</a>'
          '<span class="pill on">舞台</span>'
          '<a class="pill" href="./handbook.html#fix">應急</a>'
          '<a class="pill" href="./handbook.html#todo">待決</a>')

STAGE = """<!doctype html>
<html lang="zh-Hant" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#12305c">
<title>舞台配置與換檔 · 雄商社展 12/19</title>
__CSS__
<style>
.pills a.pill{text-decoration:none;display:inline-flex;align-items:center;justify-content:center}
[id]{scroll-margin-top:74px}
</style>
</head>
<body>
<header class="top">
  <div class="hd-in">
    <div class="kicker">舞台配置與換檔 · STAGE &amp; CHANGE-OVER</div>
    <h1>舞台<small>配置定稿 v5 · 布樂器十五分 · 撤收四步</small></h1>
    <div class="hd-meta"><span>鼓置正中貼背板</span><span>鼓後不置音箱</span><span>15 分窗口</span><span>撤收反序</span></div>
  </div>
</header>

<div class="wrap">
  <div class="sticky">
    <div class="pills">__PILLS__</div>
  </div>

__INNER__
</div>

<nav class="bottombar">
  <a href="./index.html"><i>▤</i>索引</a>
  <a href="./index.html#time"><i>◷</i>時序</a>
  <a href="./handbook.html"><i>✦</i>手冊</a>
  <a href="./stage.html" class="on"><i>▣</i>舞台</a>
  <a href="./minutes.html"><i>▦</i>紀要</a>
  <a href="./index.html#more"><i>⋯</i>更多</a>
</nav>

<script>
if(localStorage.getItem("xs-theme") === "dark") document.documentElement.dataset.theme = "dark";
</script>
</body>
</html>
"""
STAGE = STAGE.replace("__CSS__", CSS).replace("__PILLS__", _PILLS).replace("__INNER__", _stage_inner)

for _tag, _file in (("DRUM_PLAN", "drum-plan.svg"), ("DRUM_ELEV", "drum-elev.svg")):
    try:
        _svg = (OUT.parent / _file).read_text(encoding="utf-8")
    except FileNotFoundError:
        _svg = ""
    for _t in ("TPL", "STAGE"):
        pass
    TPL = TPL.replace("{{%s}}" % _tag, _svg).replace("{%s}" % _tag, _svg)
    STAGE = STAGE.replace("{{%s}}" % _tag, _svg).replace("{%s}" % _tag, _svg)

OUT.write_text(TPL, encoding="utf-8")
print("wrote", OUT, len(TPL), "chars")
(OUT.parent / "stage.html").write_text(STAGE, encoding="utf-8")
print("wrote", OUT.parent / "stage.html", len(STAGE), "chars")
