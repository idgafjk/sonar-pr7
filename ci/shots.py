import os
import sys
from playwright.sync_api import sync_playwright

host = "http://localhost:9000"
prefix = sys.argv[1]
password = os.environ["SQ_PASS"]

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1440, "height": 900}, locale="uk-UA")
    page.goto(f"{host}/sessions/new")
    page.wait_for_selector("input[name=login]", timeout=60000)
    page.fill("input[name=login]", "admin")
    page.fill("input[name=password]", password)
    page.keyboard.press("Enter")
    page.wait_for_load_state("networkidle")
    pages = {
        "dashboard": f"{host}/dashboard?id=variant-2",
        "issues": f"{host}/project/issues?id=variant-2&resolved=false",
        "measures": f"{host}/component_measures?id=variant-2",
    }
    for name, url in pages.items():
        page.goto(url)
        page.wait_for_load_state("networkidle")
        page.wait_for_timeout(4000)
        page.screenshot(path=f"shots/{prefix}-{name}.png", full_page=True)
    browser.close()
