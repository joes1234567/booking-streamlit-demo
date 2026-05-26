# 匿名預約系統（Streamlit Demo）

一個純匿名的時段預約系統 demo：訪客選時段、填暱稱、送出；管理員透過特定 URL 查看預約清單。**不登入、不收個資**（只收暱稱）。

## 功能

- **前台**（`app.py`）：顯示未來 7 天、每 30 分鐘一個可預約時段；選時段 + 填暱稱（最多 50 字元）送出；同一時段不可重複預約。
- **後台**（`pages/admin.py`，URL `/admin`）：唯讀檢視所有預約（時段 / 暱稱 / 建立時間）。

## 本地執行

```bash
pip install -r requirements.txt
streamlit run app.py
```

前台：`http://localhost:8501`　後台：`http://localhost:8501/admin`

## 技術棧

- Python 3.11+、Streamlit、SQLite（內建）
- 時區：GMT+8（台灣）
- 純邏輯模組：`slot_generator.py`（時段產生）、`booking_service.py`（預約 + 衝突檢測）、`i18n.py`（繁中訊息）
- 時段衝突保證：SQLite `UNIQUE(slot_time)` + `BEGIN IMMEDIATE` transaction 雙層保護

## ⚠️ 資料持久化說明

本 demo 使用本地 SQLite 檔案。**部署於 Streamlit Community Cloud free tier 時，app 重啟（睡眠喚醒 / 重新部署）會清空預約資料**——適合「隨時可重置的演示」，不適合長期真實使用。

若需真實持久化，升級路徑：改用外部資料庫（如 Supabase / Neon 的免費 PostgreSQL），替換 `db.py` 連線層即可，其餘純邏輯模組不動。

## 安全說明

後台 `/admin` 僅靠 URL obscurity（知道網址就能進），**非真實存取控制**。因系統純匿名、不存個資，此設計可接受。若未來要收聯絡方式，必須改為密碼保護（`st.secrets`）或登入。
