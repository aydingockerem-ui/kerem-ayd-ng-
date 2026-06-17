from fastapi import FastAPI
from playwright.sync_api import sync_playwright

app = FastAPI()

@app.get("/title")
def get_title(url: str):

    try:
        with sync_playwright() as p:

            browser = p.chromium.launch(headless=True)

            page = browser.new_page()

            page.goto(url, timeout=30000)

            title = page.title()

            browser.close()

            return {
                "url": url,
                "title": title
            }

    except Exception as e:
        return {
            "error": str(e)
        }