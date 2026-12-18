#!/usr/bin/env python3
import base64
import os
from playwright.sync_api import sync_playwright

OUT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "today.png")
URL = "https://lich-am-duong-julia.pages.dev/wallpaper.html?hobbies=music,book,badminton,swim,piano,guitar,sing"

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1280, "height": 2600})
        page.goto(URL, wait_until="networkidle")
        page.wait_for_timeout(1500)
        data_url = page.evaluate("document.getElementById('wallCanvas').toDataURL('image/png')")
        browser.close()
    _, b64 = data_url.split(",", 1)
    with open(OUT_PATH, "wb") as f:
        f.write(base64.b64decode(b64))
    print(f"Saved {OUT_PATH}")

if __name__ == "__main__":
    main()
