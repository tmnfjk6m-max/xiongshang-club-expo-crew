#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""通知設定頁：QR ＋ 安裝教學（單檔手機優先）"""
import base64, pathlib

HERE = pathlib.Path(__file__).parent
TOPIC = "xs-crew-560c8f6a"
QR = base64.b64encode((HERE / "notify-qr.png").read_bytes()).decode()
APP_STORE_URL = "https://apps.apple.com/tw/app/ntfy/id1625396347"
QR_APP = base64.b64encode((HERE / "notify-app-qr.png").read_bytes()).decode()

TPL = f'''<!DOCTYPE html>
<html lang="zh-Hant" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#12305c">
<meta name="apple-mobile-web-app-capable" content="yes">
<title>手機通知設定 · 雄商社展後台</title>
<style>
:root{{--bg:#f5f6f8;--card:#fff;--ink:#111820;--sub:#5a6672;--line:#e4e8ee;--brand:#12305c;--brand2:#2a6a9e;
--accent:#d99a2b;--warn:#b8452f;--ok:#1f8a5b;--pill:#eef2f7;--pill-ink:#3b4a5c;
--shadow:0 1px 2px rgba(16,24,40,.06),0 8px 24px rgba(16,24,40,.06)}}
html[data-theme="dark"]{{--bg:#0d1218;--card:#161e27;--ink:#e9eef4;--sub:#9aa8b6;--line:#26313c;--brand:#0f2136;
--brand2:#5d9bd0;--accent:#e6b04a;--warn:#e07a5f;--ok:#3fae7d;--pill:#1e2831;--pill-ink:#b8c6d4;
--shadow:0 1px 2px rgba(0,0,0,.4),0 10px 30px rgba(0,0,0,.35)}}
*{{box-sizing:border-box;-webkit-tap-highlight-color:transparent}}
html,body{{margin:0;padding:0}}
body{{background:var(--bg);color:var(--ink);font-size:16px;line-height:1.72;
font-family:-apple-system,BlinkMacSystemFont,"PingFang TC","Noto Sans TC","Microsoft JhengHei",sans-serif;-webkit-font-smoothing:antialiased}}
.wrap{{max-width:720px;margin:0 auto;padding:0 14px 96px}}
header.top{{color:#fff;background:linear-gradient(155deg,#0d2544,#12305c 45%,#22557f 80%,#2f6f97);padding:calc(env(safe-area-inset-top) + 16px) 16px 16px}}
.hd-in{{max-width:720px;margin:0 auto}}
.kicker{{font-size:11px;letter-spacing:.18em;color:#a9c8e4;margin-bottom:6px}}
h1{{font-size:20px;margin:0 0 4px}} h1 small{{display:block;font-size:12px;font-weight:400;color:#c7dcee;margin-top:3px}}
.panel{{background:var(--card);border:1px solid var(--line);border-radius:16px;box-shadow:var(--shadow);padding:16px;margin-top:12px}}
.panel h2{{font-size:15px;margin:0 0 10px;display:flex;gap:8px;align-items:center}}
.panel h2 em{{font-style:normal;font-size:11px;font-weight:400;color:var(--sub);background:var(--pill);padding:1px 7px;border-radius:99px}}
.qrbox{{text-align:center;padding:6px 0 2px}}
.qrbox img{{width:188px;height:188px;border-radius:12px;background:#fff;padding:8px;border:1px solid var(--line)}}
.qrbox p{{font-size:12.5px;color:var(--sub);margin:8px 0 0}}
.topic{{display:flex;gap:8px;margin-top:12px}}
.topic code{{flex:1;min-width:0;font-family:ui-monospace,Menlo,monospace;font-size:13px;background:var(--pill);
border:1px solid var(--line);border-radius:10px;padding:9px 11px;word-break:break-all;text-align:center}}
.topic button{{border:1px solid var(--line);background:var(--card);color:var(--pill-ink);border-radius:10px;padding:0 14px;font-size:13px;font-family:inherit}}
.steps{{counter-reset:s;list-style:none;padding:0;margin:0}}
.steps li{{counter-increment:s;position:relative;padding:10px 0 10px 38px;border-top:1px dashed var(--line);font-size:14.5px}}
.steps li:first-child{{border-top:0}}
.steps li::before{{content:counter(s);position:absolute;left:0;top:11px;width:24px;height:24px;border-radius:50%;
background:var(--brand);color:#fff;font-size:12.5px;display:flex;align-items:center;justify-content:center;font-weight:700}}
.steps b{{color:var(--brand2)}}
.btn{{width:100%;border:0;border-radius:12px;padding:12px;font-size:15px;font-family:inherit;background:var(--brand);color:#fff;margin-top:10px}}
.btn.ghost{{background:transparent;color:var(--brand2);border:1px solid var(--line)}}
.res{{font-size:13px;text-align:center;margin-top:8px;min-height:20px}}
.note{{font-size:12px;color:var(--sub);margin-top:10px;padding-top:8px;border-top:1px dashed var(--line)}}
.alert{{border-left:3px solid var(--warn);background:var(--pill);border-radius:0 8px 8px 0;padding:9px 12px;font-size:13px;margin:8px 0}}
.alert b{{color:var(--warn)}}
.bottombar{{position:fixed;left:0;right:0;bottom:0;z-index:20;display:flex;background:var(--card);border-top:1px solid var(--line);padding:6px 0 calc(env(safe-area-inset-bottom) + 6px)}}
.bottombar a{{flex:1;text-align:center;text-decoration:none;color:var(--sub);font-size:11px;display:flex;flex-direction:column;align-items:center;gap:2px}}
.bottombar a i{{font-style:normal;font-size:17px}} .bottombar a.on{{color:var(--brand2);font-weight:600}}
</style>
</head>
<body>
<header class="top">
  <div class="hd-in">
    <div class="kicker">通知設定 · NOTIFY</div>
    <h1>手機通知設定<small>後台一更新，手機即響；約兩分鐘</small></h1>
  </div>
</header>

<div class="wrap">
  <div class="panel">
    <h2>掃碼安裝 App<em>最快</em></h2>
    <div class="qrbox">
      <img src="data:image/png;base64,{QR_APP}" alt="ntfy App Store QR">
      <p>相機掃此碼 → App Store「ntfy」頁 → 取得</p>
    </div>
    <div class="topic">
      <code id="tp">{TOPIC}</code>
      <button id="cp">複製</button>
    </div>
    <div class="note">碼為 App Store 下載頁；裝好後於 App 內貼上話題訂閱。勿將此話題貼到公開群；知此字串者可收訊。故通知只載「哪幾檔更新」，不含金額與人名。</div>
  </div>

  <div class="panel">
    <h2>三步教學<em>iPhone</em></h2>
    <ol class="steps">
      <li>掃上方碼，或至 App Store 搜 <b>ntfy</b>（開發者 Philipp Heckel，免費）→ 安裝。</li>
      <li>開 App → 右上 <b>＋</b> → <b>Subscribe to topic</b> → 貼上上面話題 → Subscribe。</li>
      <li>回手機「設定 → 通知 → ntfy」→ 允許通知、開<b>橫幅</b>與<b>聲音</b>。</li>
    </ol>
    <div class="note">若三分鐘內未響：先確認 App 內該話題存在、再查系統通知權限；公司 Wi-Fi 或 VPN 偶擋推播，可換行動網路試。</div>
  </div>

  <div class="panel">
    <h2>自測路徑<em>只響自己</em></h2>
    <ol class="steps">
      <li><b>App 內</b>：點該話題進入 → 右上 <b>⋯</b> → <b>Send test notification</b>。此則只在本機生成，不經伺服器，同話題他人不響。<br><span style="font-size:12.5px;color:var(--sub)">Android 為話題頁三點選單；iOS 若無此項，逕用下法。</span></li>
      <li><b>系統層</b>：iPhone 設定 → 通知 → <b>ntfy</b> → 開「允許通知」、樣式選<b>橫幅</b>、開<b>聲音</b>；再開「立即遞送」以免延遲。</li>
      <li><b>實測</b>：由管理者至 GitHub → Actions → 「後台更新通知」→ <b>Run workflow</b>，發一則真推播；或待下一次真實更新。</li>
    </ol>
    <div class="note">本頁不設發送鈕，故任何人閱此頁皆不能驚動他人。</div>
  </div>

  <div class="panel">
    <h2>何時會響<em>觸發</em></h2>
    <p style="font-size:14px;margin:4px 0">GitHub 收到推送，且變更含下列任一頁時，發一則：</p>
    <div class="topic" style="flex-wrap:wrap;gap:6px">
      <code style="flex:0 0 auto">handbook.html</code>
      <code style="flex:0 0 auto">index.html</code>
      <code style="flex:0 0 auto">briefing.html</code>
      <code style="flex:0 0 auto">minutes.html</code>
    </div>
    <div class="note">財務頁 <code>finance.html</code> 是否列入，待定；列入則每次改價皆通知。</div>
  </div>

  <div class="panel">
    <h2>替代方案<em>可換</em></h2>
    <p style="font-size:14px;margin:4px 0"><b>Bark</b>——iOS 原生，較穩；App 給一組 key，改推播目標即可。</p>
    <p style="font-size:14px;margin:4px 0"><b>Telegram／飛書／釘釘群機器人</b>——多人共管，群內留痕。</p>
    <p style="font-size:14px;margin:4px 0"><b>自架 ntfy</b>——全私有，需一台常開主機。</p>
    <div class="alert"><b>前提</b>——頁面現仍在本機，未推送；推上 GitHub 後此機制方生效。</div>
  </div>
</div>

<nav class="bottombar">
  <a href="./index.html"><i>▤</i>索引</a>
  <a href="./handbook.html"><i>✦</i>手冊</a>
  <a href="./minutes.html"><i>▦</i>紀要</a>
  <a href="./notify.html" class="on"><i>🔔</i>通知</a>
  <a href="./index.html#more"><i>⋯</i>更多</a>
</nav>

<script>
const topic = "{TOPIC}";
document.getElementById("cp").addEventListener("click", async () => {{
  try {{ await navigator.clipboard.writeText(topic); }} catch (e) {{}}
  const b = document.getElementById("cp"); b.textContent = "已複製"; setTimeout(() => b.textContent = "複製", 1500);
}});

if (localStorage.getItem("xs-theme") === "dark") document.documentElement.dataset.theme = "dark";
</script>
</body>
</html>
'''
(HERE / "notify.html").write_text(TPL, encoding="utf-8")
print("wrote notify.html", len(TPL), "chars")
