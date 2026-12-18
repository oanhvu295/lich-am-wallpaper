import base64
import os
from urllib.parse import urlencode
from flask import Flask, Response, request
from playwright.sync_api import sync_playwright

app = Flask(__name__)
BASE_URL = "https://lich-am-duong-julia.pages.dev/wallpaper.html"

@app.route("/")
@app.route("/wallpaper.png")
def wallpaper():
    qs = urlencode(request.args)
    target = f"{BASE_URL}?{qs}" if qs else BASE_URL
    with sync_playwright() as p:
        browser = p.chromium.launch(args=["--no-sandbox", "--disable-dev-shm-usage", "--disable-gpu"])
        page = browser.new_page(viewport={"width": 1280, "height": 2600})
        page.goto(target, wait_until="networkidle")
        page.wait_for_timeout(1200)
        data_url = page.evaluate("document.getElementById('wallCanvas').toDataURL('image/png')")
        browser.close()
    _, b64 = data_url.split(",", 1)
    return Response(base64.b64decode(b64), mimetype="image/png", headers={"Cache-Control": "no-store"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
