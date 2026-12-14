# Aero 合併產品平台

依據講義第 19、20 頁建立的 Jack（產品展示）與 Merry（客戶詢價 + 共用後台）合併平台。
此版本刻意 **尚未使用 SPA**，也 **未使用美化 Skill**，並保留兩個明顯的 BUG 與非 SPA 缺點作為後續重構與除錯示範。

## 技術架構
- **Frontend**: 原生 HTML / CSS / JavaScript（多頁式 MPA：`index.html`、`inquiry.html`、`admin.html`，無 Build Step）
- **Backend**: Python / FastAPI（`Router -> Service -> Repository` 分層）
- **Database**: PostgreSQL（使用 `psycopg` 讀取 `.env` 中的 `DATABASE_URL`，可接本機 PostgreSQL 或雲端 Neon）

## 啟動方式
```powershell
pip install -r requirements.txt
cd backend
uvicorn app.main:app --reload --port 8000
```
啟動後開啟瀏覽器前往：`http://127.0.0.1:8000/index.html`

預設共用帳號：
- `jack` / `aero123`（admin）
- `merry` / `aero123`（admin）
- `guest` / `guest123`（customer）

登入表單已修正，會送出後端要求的 username 欄位。若需使用 database/init_db.py 建立本機 PostgreSQL 資料庫，先在執行環境設定 DATABASE_ADMIN_URL。應用程式的連線設定請參考 .env.example，未設定 DATABASE_URL 時會使用記憶體模式。

## Vercel 與 Neon

從 GitHub 匯入時，讓 Vercel 專案使用儲存庫根目錄，並使用 FastAPI 框架。專案入口由 pyproject.toml 指定。

在 Vercel 將 Neon 資料庫連接至本專案。後端優先使用伺服器環境變數 DATABASE_URL，未設定時讀取 POSTGRES_URL。請為所需的部署環境啟用該變數，再重新部署。第一次啟動時，應用程式會在指定資料庫建立資料表和課堂範例資料。

部署完成後，先檢查 /api/health 的 database_mode 是否為 postgresql，再檢查 /api/products 是否能從資料庫載入產品。
