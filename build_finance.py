#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""財務頁：黑馬音響估價單（AES-GCM 加密，四位密碼 0000）
明文不入檔：先組內容 → node 加密 → 只寫密文進 finance.html
"""
import base64, json, pathlib, subprocess

OUT = pathlib.Path(__file__).parent / "finance.html"
PASS = "0000"
ITER = 200000

ITEMS1 = [
    ("混音器 TF1", "1", "台"),
    ("筆記型電腦", "1", "台"),
    ("監聽喇叭", "2", "只"),
    ("主喇叭", "4", "只"),
    ("音訊擴大器", "2", "台"),
    ("穩壓器", "1", "台"),
    ("無線麥克風", "8", "支"),
    ("樂器收音設備套組", "1", "式"),
    ("喇叭腳架", "4", "支"),
    ("工作人員", "3", "名"),
]
ITEMS1B = [
    ("監聽喇叭", "1", "只"),
    ("主喇叭", "2", "只"),
    ("音訊擴大器", "1", "台"),
    ("腳架", "2", "支"),
    ("20 吋低音喇叭", "2", "只"),
]
ITEMS3 = [
    ("電子琴", "1", "顆"),
    ("吉他", "2", "顆"),
    ("低音貝斯吉他", "1", "顆"),
    ("鼓組", "1", "顆"),
]
STAGE = [
    ("桁架結構（大圖輸出）", "1", "式", "11,000"),
    ("舞台 24×15×3", "1", "台", "10,800"),
    ("拱型帳篷 6×1,500", "6", "格", "9,000"),
    ("樂器音箱一組", "1", "組", "6,581"),
]

def rows(items, price=""):
    out = []
    for n, q, u in items:
        out.append(f"<tr><td>{n}</td><td class='n'>{q}</td><td class='n'>{u}</td><td class='n'>{price}</td></tr>")
    return "".join(out)

CONTENT = f"""
<div class="qhead">
  <div>
    <div class="co">黑馬音響</div>
    <div class="sub">估價單　No. <b>HM-1151219</b></div>
  </div>
  <div class="qmeta">
    <span>估價日期 115/12/1</span>
    <span>活動日 115/12/19</span>
    <span>地點 高雄高商</span>
  </div>
</div>

<table class="q">
  <thead><tr><th>品名</th><th>數量</th><th>單位</th><th>金額</th></tr></thead>
  <tbody>
    <tr class="grp"><td colspan="4">一、音響系統（一式 15,000）</td></tr>
    <tr class="sub2"><td colspan="4">1　標準音響設備</td></tr>
    {rows(ITEMS1)}
    <tr class="sub2"><td colspan="4">2　優惠設備（長期客戶專屬優惠，不另計價）</td></tr>
    {rows(ITEMS1B)}
    <tr class="grp"><td colspan="4">二、舞台結構與周邊</td></tr>
    {"".join(f"<tr><td>{n}</td><td class='n'>{q}</td><td class='n'>{u}</td><td class='n'>{p}</td></tr>" for n,q,u,p in STAGE)}
    <tr class="sub2"><td colspan="4">樂器音箱一組（下開四目，18 號插片自備）</td></tr>
    {rows(ITEMS3)}
  </tbody>
  <tfoot>
    <tr><td colspan="3">小計</td><td class="n">52,381</td></tr>
    <tr><td colspan="3">營業稅 5%</td><td class="n">2,619</td></tr>
    <tr class="tot"><td colspan="3">總計（含稅）</td><td class="n">55,000</td></tr>
  </tfoot>
</table>

<div class="terms">
  <h4>備註</h4>
  <ol>
    <li>上列金額均含營業稅。</li>
    <li>含運輸、安裝、拆卸與技術人員 3 名。</li>
    <li>整組計價，不單項拆售。</li>
    <li>器材如有異動，事先知會。</li>
    <li>付款方式與報價有效期另議。</li>
  </ol>
  <p class="tiny">桁架結構 600×365 公分；圖案 590×265 公分。腳架標準 4 支＋優惠 2 支＝6 支。</p>
</div>

<div class="sign">
  <div>負責人　陳世芳　0910-768-823</div>
  <div>統一編號　　　　　　　發票章</div>
</div>

<div class="warnbox">
  <b>此頁僅供財務核價。</b>含廠商報價與利潤結構，不得轉傳社團、家長或非財務人員；對校方報價以 PDF 正式版為準。
</div>
"""

ENC_JS = r"""
const crypto = require('crypto');
const fs = require('fs');
const pass = process.argv[1], iter = +process.argv[2], plain = fs.readFileSync(process.argv[3]);
const salt = crypto.randomBytes(16), iv = crypto.randomBytes(12);
const key = crypto.pbkdf2Sync(pass, salt, iter, 32, 'sha256');
const c = crypto.createCipheriv('aes-256-gcm', key, iv);
const ct = Buffer.concat([c.update(plain), c.final()]);
console.log(JSON.stringify({
  salt: salt.toString('base64'), iv: iv.toString('base64'),
  ct: ct.toString('base64'), tag: c.getAuthTag().toString('base64'),
  iter: iter, v: 1
}));
"""

PDF = pathlib.Path.home()/"DoubaoWork/chats/2026-12-01/new-chat-18/黑馬音響_估價單_高雄高商_1151219.pdf"
pdf_b64 = base64.b64encode(PDF.read_bytes()).decode()
PAYLOAD = json.dumps({"html": CONTENT, "pdf": pdf_b64,
                      "name": "黑馬音響_估價單_高雄高商_1151219.pdf",
                      "size": PDF.stat().st_size}, ensure_ascii=False)

tmp = pathlib.Path("/tmp/finance_plain.json")
tmp.write_text(PAYLOAD, encoding="utf-8")
res = subprocess.run(["node", "-e", ENC_JS, PASS, str(ITER), str(tmp)],
                     capture_output=True, text=True)
if res.returncode != 0:
    raise SystemExit(res.stderr)
blob = json.loads(res.stdout)
tmp.unlink()

# 回驗：node 解一次，確認密文可還原
CHK = r"""
const crypto=require('crypto');
const b=JSON.parse(process.argv[1]),pass=process.argv[2];
const key=crypto.pbkdf2Sync(pass,Buffer.from(b.salt,'base64'),b.iter,32,'sha256');
const d=crypto.createDecipheriv('aes-256-gcm',key,Buffer.from(b.iv,'base64'));
d.setAuthTag(Buffer.from(b.tag,'base64'));
const out=Buffer.concat([d.update(Buffer.from(b.ct,'base64')),d.final()]);
process.stdout.write(out);
"""
chk = subprocess.run(["node", "-e", CHK, json.dumps(blob), PASS], capture_output=True, text=True)
assert chk.returncode == 0 and chk.stdout.strip() == PAYLOAD.strip(), "密文回驗失敗"
print("密文回驗 OK，內含紀要", len(CONTENT), "字元＋PDF", PDF.stat().st_size, "byte；密文", len(blob["ct"]), "字元")

TPL = f'''<!DOCTYPE html>
<html lang="zh-Hant" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#12305c">
<meta name="robots" content="noindex,nofollow">
<title>限閱 · 音響估價單</title>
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
header.top{{color:#fff;background:linear-gradient(155deg,#0d2544,#12305c 45%,#22557f 80%,#2f6f97);padding:calc(env(safe-area-inset-top) + 16px) 16px 16px}}
.hd-in{{max-width:720px;margin:0 auto}}
.kicker{{font-size:11px;letter-spacing:.18em;color:#a9c8e4;margin-bottom:6px}}
h1{{font-size:20px;margin:0 0 4px}} h1 small{{display:block;font-size:12px;font-weight:400;color:#c7dcee;margin-top:3px}}
.gate{{background:var(--card);border:1px solid var(--line);border-radius:18px;box-shadow:var(--shadow);
padding:22px 18px;margin-top:16px;text-align:center}}
.lock{{font-size:30px;line-height:1}}
.gate h2{{font-size:16px;margin:10px 0 4px}}
.gate p{{font-size:13px;color:var(--sub);margin:4px 0 0}}
.pinrow{{display:flex;gap:8px;justify-content:center;margin:16px 0 6px}}
.pin{{width:46px;height:54px;text-align:center;font-size:22px;font-family:ui-monospace,Menlo,monospace;
border:1px solid var(--line);border-radius:12px;background:var(--pill);color:var(--ink);padding:0}}
.pin:focus{{outline:none;border-color:var(--brand2);box-shadow:0 0 0 3px rgba(42,106,158,.15)}}
.btn{{border:0;border-radius:12px;padding:11px 18px;font-size:15px;font-family:inherit;background:var(--brand);color:#fff;margin-top:10px}}
.btn:disabled{{opacity:.55}}
.err{{color:var(--warn);font-size:13px;min-height:20px;margin-top:6px}}
.hint{{font-size:12px;color:var(--sub);margin-top:12px;line-height:1.6}}
.doc{{margin-top:14px}}
.pdfbtn{{display:block;text-align:center;text-decoration:none;background:var(--brand);color:#fff;
border-radius:12px;padding:11px;font-size:14.5px;margin-bottom:12px}}
.doc[hidden]{{display:none}}
.q{{width:100%;border-collapse:collapse;font-size:13px;background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden}}
.q th{{background:var(--pill);text-align:left;padding:7px 8px;font-size:12px;color:var(--pill-ink)}}
.q td{{border-top:1px solid var(--line);padding:6px 8px}}
.q .n{{text-align:right;font-family:ui-monospace,Menlo,monospace;font-size:12.5px;white-space:nowrap}}
.q tr.grp td{{background:rgba(18,48,92,.07);font-weight:700;font-size:13.5px}}
html[data-theme="dark"] .q tr.grp td{{background:rgba(93,155,208,.14)}}
.q tr.sub2 td{{color:var(--brand2);font-weight:600;font-size:12.5px;padding-left:14px}}
.q tfoot td{{font-weight:700;background:var(--pill)}}
.q tr.tot td{{font-size:15px;color:var(--warn)}}
.qhead{{display:flex;justify-content:space-between;align-items:flex-end;gap:10px;margin:4px 0 10px}}
.co{{font-size:18px;font-weight:700;letter-spacing:.04em}}
.sub{{font-size:12px;color:var(--sub)}}
.qmeta{{display:flex;flex-direction:column;align-items:flex-end;gap:2px;font-size:11.5px;color:var(--sub)}}
.terms{{margin-top:14px;font-size:13px;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px}}
.terms h4{{margin:0 0 6px;font-size:13px}} .terms ol{{margin:0;padding-left:20px}} .terms li{{margin:2px 0}}
.tiny{{font-size:11.5px;color:var(--sub);margin:8px 0 0}}
.sign{{margin-top:12px;display:flex;justify-content:space-between;font-size:12.5px;color:var(--sub);gap:12px;flex-wrap:wrap}}
.warnbox{{margin-top:14px;border-left:3px solid var(--warn);background:var(--pill);border-radius:0 8px 8px 0;padding:9px 12px;font-size:12.5px}}
.warnbox b{{color:var(--warn)}}
.bottombar{{position:fixed;left:0;right:0;bottom:0;z-index:20;display:flex;background:var(--card);border-top:1px solid var(--line);padding:6px 0 calc(env(safe-area-inset-bottom) + 6px)}}
.bottombar a{{flex:1;text-align:center;text-decoration:none;color:var(--sub);font-size:11px;display:flex;flex-direction:column;align-items:center;gap:2px}}
.bottombar a i{{font-style:normal;font-size:17px}} .bottombar a.on{{color:var(--brand2);font-weight:600}}
</style>
</head>
<body>
<header class="top">
  <div class="hd-in">
    <div class="kicker">限閱文件 · FINANCE ONLY</div>
    <h1>黑馬音響估價單<small>雄商社展 12/19 · 僅限財務人員查閱</small></h1>
  </div>
</header>

<div class="wrap">
  <div class="gate" id="gate">
    <div class="lock">🔒</div>
    <h2>此頁受密碼保護</h2>
    <p>備註：僅限財務人員查閱</p>
    <div class="pinrow">
      <input class="pin" id="p0" inputmode="numeric" maxlength="1" autocomplete="off">
      <input class="pin" id="p1" inputmode="numeric" maxlength="1" autocomplete="off">
      <input class="pin" id="p2" inputmode="numeric" maxlength="1" autocomplete="off">
      <input class="pin" id="p3" inputmode="numeric" maxlength="1" autocomplete="off">
    </div>
    <div class="err" id="err"></div>
    <button class="btn" id="go">解鎖</button>
    <div class="hint" id="hint">四位數字。連錯三次，請向總召索取。</div>
  </div>
  <div class="doc" id="doc" hidden></div>
</div>

<nav class="bottombar">
  <a href="./index.html"><i>▤</i>索引</a>
  <a href="./index.html#time"><i>◷</i>時序</a>
  <a href="./handbook.html"><i>✦</i>手冊</a>
  <a href="./minutes.html"><i>▦</i>紀要</a>
  <a href="./finance.html" class="on"><i>⛨</i>財務</a>
</nav>

<script>
const BLOB = {json.dumps(blob)};
const $ = id => document.getElementById(id);
const pins = [$("p0"), $("p1"), $("p2"), $("p3")];
let tries = 0;

pins.forEach((el, i) => {{
  el.addEventListener("input", () => {{
    el.value = el.value.replace(/\\D/g, "").slice(0, 1);
    if (el.value && i < 3) pins[i + 1].focus();
  }});
  el.addEventListener("keydown", e => {{
    if (e.key === "Backspace" && !el.value && i > 0) pins[i - 1].focus();
    if (e.key === "Enter") $("go").click();
  }});
}});
$("p0").focus();

const b64 = s => Uint8Array.from(atob(s), c => c.charCodeAt(0));

async function unlock(pin) {{
  const base = await crypto.subtle.importKey("raw", new TextEncoder().encode(pin), "PBKDF2", false, ["deriveKey"]);
  const key = await crypto.subtle.deriveKey(
    {{ name: "PBKDF2", salt: b64(BLOB.salt), iterations: BLOB.iter, hash: "SHA-256" }},
    base, {{ name: "AES-GCM", length: 256 }}, false, ["decrypt"]);
  const ct = b64(BLOB.ct), tag = b64(BLOB.tag);
  const buf = new Uint8Array(ct.length + tag.length);
  buf.set(ct); buf.set(tag, ct.length);
  const out = await crypto.subtle.decrypt({{ name: "AES-GCM", iv: b64(BLOB.iv) }}, key, buf);
  return new TextDecoder().decode(out);
}}

$("go").addEventListener("click", async () => {{
  const pin = pins.map(p => p.value).join("");
  const err = $("err");
  if (pin.length < 4) {{ err.textContent = "請輸入四位數字。"; return; }}
  $("go").disabled = true; err.textContent = "";
  try {{
    const payload = JSON.parse(await unlock(pin));
    $("doc").innerHTML = payload.html;
    const bin = atob(payload.pdf), buf = new Uint8Array(bin.length);
    for (let i = 0; i < bin.length; i++) buf[i] = bin.charCodeAt(i);
    const url = URL.createObjectURL(new Blob([buf], {{ type: "application/pdf" }}));
    const bar = document.createElement("a");
    bar.className = "pdfbtn";
    bar.href = url;
    bar.download = payload.name;
    bar.textContent = "⬇ 下載 PDF 原檔（" + Math.round(payload.size / 1024) + " KB）";
    $("doc").prepend(bar);
    $("doc").hidden = false;
    $("gate").hidden = true;
    localStorage.removeItem("xs-fin");
    window.scrollTo({{ top: 0, behavior: "instant" }});
  }} catch (e) {{
    tries++;
    err.textContent = tries >= 3 ? "已連錯三次，請向總召確認密碼。" : "密碼不符（" + tries + "/3）。";
    pins.forEach(p => p.value = "");
    $("p0").focus();
    if (tries >= 3) $("go").disabled = true;
  }} finally {{
    if (tries < 3) $("go").disabled = false;
  }}
}});

/* 每次載入都須重輸；不落任何憑證於本機 */
if (localStorage.getItem("xs-fin") === "1") {{
  $("hint").textContent = "此機曾解鎖過；為安全計，重載後仍須再輸入。";
}}
</script>
</body>
</html>
'''

OUT.write_text(TPL, encoding="utf-8")
print("wrote", OUT, len(TPL), "chars（含密文，明文未落檔）")
