import os
import socket
from datetime import datetime, timezone

from flask import Flask

app = Flask(__name__)

PAGE = """<!doctype html>
<html>
<head>
<meta charset="utf-8">
<title>Deployed with DeployHub</title>
<style>
  body{{font-family:system-ui,sans-serif;background:#0f2742;color:#fff;
       display:flex;align-items:center;justify-content:center;height:100vh;margin:0}}
  .card{{background:#17375e;padding:32px 48px;border-radius:12px;text-align:center}}
  code{{background:#0f2742;padding:2px 8px;border-radius:4px}}
</style>
</head>
<body>
  <div class="card">
    <h1>It works! Deployed with DeployHub</h1>
    <p>Served from container: <code>{host}</code></p>
    <p>Server time (UTC): <code>{now}</code></p>
    <p>Version: <code>{version}</code></p>
  </div>
</body>
</html>"""


@app.route("/")
def home():
    return PAGE.format(
        host=socket.gethostname(),
        now=datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S"),
        version=os.environ.get("APP_VERSION", "1.0"),
    )


@app.route("/health")
def health():
    return {"status": "ok"}, 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
