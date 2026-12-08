from flask import Flask, jsonify, render_template, request
from pathlib import Path
import json, os, random, re

app = Flask(__name__)
DATA = Path(__file__).parent / "data" / "hakka_data.json"

def read_data():
    with DATA.open(encoding="utf-8") as file:
        return json.load(file)

@app.get("/")
def home():
    return render_template("index.html")

@app.get("/api/data")
def api_data():
    try:
        return jsonify(read_data())
    except (OSError, json.JSONDecodeError):
        app.logger.exception("Cannot read data file")
        return jsonify(error="資料庫暫時無法讀取"), 500

@app.get("/api/words")
def api_words():
    data = read_data()
    query = request.args.get("q", "").strip().casefold()
    category = request.args.get("category", "").strip()
    words = data["dictionary"]
    if query:
        words = [word for word in words if query in " ".join(map(str, word.values())).casefold()]
    if category:
        words = [word for word in words if word["category"] == category]
    return jsonify(words)

@app.post("/api/transliterate")
def transliterate():
    body = request.get_json(silent=True) or {}
    source = str(body.get("text", ""))[:500]
    result = source
    for rule in sorted(read_data()["transliteration_rules"], key=lambda item: len(item["source"]), reverse=True):
        result = re.sub(re.escape(rule["source"]), rule["target"], result, flags=re.IGNORECASE)
    return jsonify(source=source, result=result,
                   notice="創作近似轉寫，非標準音標；請依母語者發音校訂。")

@app.post("/api/idea")
def idea():
    body = request.get_json(silent=True) or {}
    templates = read_data()["templates"]
    matching = [item for item in templates if all(not body.get(key) or item[field] == body[key]
                 for key, field in (("theme", "theme"), ("style", "style"), ("language", "language")))]
    return jsonify(random.choice(matching or templates))

@app.errorhandler(404)
def not_found(_error):
    if request.path.startswith("/api/"):
        return jsonify(error="找不到此 API 路徑"), 404
    return render_template("error.html", code=404, message="找不到這個頁面"), 404

@app.errorhandler(500)
def server_error(_error):
    app.logger.exception("Unhandled server error")
    if request.path.startswith("/api/"):
        return jsonify(error="伺服器發生錯誤，請稍後再試"), 500
    return render_template("error.html", code=500, message="伺服器暫時出了點狀況"), 500

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)

