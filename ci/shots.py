import os
import sys
from playwright.sync_api import sync_playwright

host = "http://localhost:9000"
prefix = sys.argv[1]
password = os.environ["SQ_PASS"]

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1440, "height": 1300}, locale="uk-UA")
    page.goto(f"{host}/sessions/new")
    page.wait_for_selector("input[name=login]", timeout=60000)
    page.fill("input[name=login]", "admin")
    page.fill("input[name=password]", password)
    page.get_by_role("button", name="Log in").click()
    page.wait_for_url(lambda u: "/sessions/new" not in u, timeout=60000)
    page.wait_for_load_state("networkidle")
    pages = {
        "dashboard": f"{host}/dashboard?id=variant-2&codeScope=overall",
        "issues": f"{host}/project/issues?id=variant-2&resolved=false",
        "measures": f"{host}/component_measures?id=variant-2",
    }
    for name, url in pages.items():
        page.goto(url)
        page.wait_for_load_state("networkidle")
        page.wait_for_timeout(4000)
        try:
            page.get_by_role("button", name="Dismiss", exact=True).wait_for(timeout=8000)
        except Exception:
            print("no popup on", name)
        for title in ("Dismiss", "Overall Code"):
            for role in ("button", "tab"):
                item = page.get_by_role(role, name=title, exact=True)
                if item.count():
                    item.first.click()
                    page.wait_for_timeout(1500)
                    break
        page.screenshot(path=f"shots/{prefix}-{name}.png", full_page=True)
    browser.close()
