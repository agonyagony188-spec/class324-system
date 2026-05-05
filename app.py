from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "网站已成功运行！"

# Render专用写法
import os
port = int(os.environ.get("PORT", 10000))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=port)
