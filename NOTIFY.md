# 後台更新通知 · 設定說明

目標：網站任一支頁面更新並推上 GitHub 後，手機立刻收到一則通知，點開即進手冊。

---

## 一、原理

```
本地改檔 → git push → GitHub Actions（.github/workflows/notify.yml）
        → 只比對五支頁面 → 發一則到 ntfy 話題 → iPhone 通知
```

不經伺服器、不需架站、不收費；ntfy 為公開推播服務，亦可自架。

**監看五檔**：`handbook.html`、`index.html`、`briefing.html`、`minutes.html`、`finance.html`。其餘檔案（如 build 腳本、README）異動不發，免擾。

---

## 二、一次性設定（約兩分鐘）

![ntfy 訂閱 QR](./notify-qr.png)

**掃碼**：以 iPhone 相機掃上方碼 → 開話題頁 → 按 Subscribe。
**或手動**：

1. App Store 搜 **ntfy**（開發者 Philipp Heckel，免費）→ 安裝。
2. 開 App → 右上 **＋** → *Subscribe to topic* → 輸入 `xs-crew-560c8f6a` → Subscribe。
3. 設定 → 通知 → ntfy → 允許通知，開**橫幅**與**聲音**。

> 站內另有專頁 `notify.html`：QR、複製話題、一鍵發測試通知俱在。
> 想換話題：改 `notify.yml` 內 `TOPIC` 一行（並重出 QR），舊話題即失效。

---

## 三、測試

- 2026-12-01 已由本機發一則〈連線測試〉至該話題；若已訂閱而未見，先查 App 通知權限。
- 自測請用 ntfy App 內「Send test notification」：不經網路、不外發，只響本機（頁面按鈕已撤，以免驚動全隊）。
- 上線後可至 GitHub → Actions → 「後台更新通知」→ **Run workflow** 手動觸發一次。
- 若三分鐘未響：先確認 App 內該話題存在，再查系統權限；公司 Wi-Fi 或 VPN 偶擋推播，可換行動網路。

---

## 四、隱私與界線

- ntfy 話題為**公開可訂閱**，任何人知此字串即可收訊。故通知正文只寫「哪幾支檔案更新」與 commit 訊息，**不含金額、人名、報價**。
- 財務頁連結仍受密碼保護；通知只是門鈴，不遞文件。
- 若嫌公開，可改：
  - **Bark**（iOS 原生，需 App 給的 key，較穩）——把 curl 目標換成 `https://api.day.app/<key>/標題/內容`。
  - **Telegram Bot** 或 **飛書／釘釘群機器人**——群內留痕，適合多人共管。
  - **自架 ntfy**——完全私有，需一台常開主機。

---

## 五、前提

現況：頁面皆在本機，尚未推送；workflow 亦未提交。要生效須：

1. 將 `handbook.html`、`minutes.html`、`briefing.html`、`index.html`、`finance.html`、`.github/`、`build_*.py` 一併 commit；
2. `git push origin main`；
3. 待 Actions 跑畢（約一分），手機即收。

財務頁含加密之 PDF（約 1 MB），推前請再確認是否可上公網；若不可，可先只推其餘四頁，workflow 之 `paths` 去掉 `finance.html` 一行。
