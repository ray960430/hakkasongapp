# 客韻詞庫 HakkaLyric Lab

客語拼音對照、創作轉寫輔助、歌曲靈感與 Suno/Udio Prompt 工具。使用 Flask、原生 JavaScript 與 JSON 資料檔，無前端建置步驟。

## 本機啟動

需求：Python 3.11 以上。

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS / Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

瀏覽 http://localhost:5000。正式啟動可使用 `gunicorn app:app`；服務會讀取 Render 提供的 `PORT`。

## GitHub 推送

```bash
git init
git add .
git commit -m "Build HakkaLyric Lab"
git branch -M main
git remote add origin https://github.com/<YOUR-USER>/<YOUR-REPO>.git
git push -u origin main
```

## Render 部署

在 Render 選 **New + → Blueprint** 並連結 GitHub 儲存庫，Render 會讀取 `render.yaml`；或建立 Web Service，Runtime 選 Python，Build Command 填 `pip install -r requirements.txt`，Start Command 填 `gunicorn app:app`。服務綁定平台提供的 `PORT`。

本專案的詞庫是隨程式庫版本控管的 JSON 檔，部署重啟不會清空初始資料。Render 免費服務的本機檔案系統不適合作為使用者持久化資料庫；如需讓使用者新增內容在重新部署後保留，請改接 PostgreSQL 或持久磁碟。

## API

- `GET /api/data`：取得詞庫、轉寫規則、模板與選項
- `GET /api/words?q=桐花&category=在地文化`：搜尋詞彙
- `POST /api/transliterate`：JSON `{ "text": "ngaiˇ chṳ̀" }`
- `POST /api/idea`：JSON 可選 `theme`、`style`、`language`

## 發音資料說明

初始字詞及轉寫是操作示範與創作靈感，AI 唱歌用轉寫為近似提示，不等同標準音標或發音保證。不同腔調、地區及慣用拼法可能不同，正式出版或教學前請由相應腔調的母語者審校。

