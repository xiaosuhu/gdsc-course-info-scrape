import json, sys, re
from playwright.sync_api import sync_playwright

AUTH = "auth_atlas.json"

def main():
    course = sys.argv[1] if len(sys.argv) > 1 else None
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        ctx = b.new_context(storage_state=AUTH)
        page = ctx.new_page()
        if course:
            page.goto(f"https://atlas.ai.umich.edu/search?q={course}", wait_until="domcontentloaded")
            # ...do whatever and print JSON...
            print(json.dumps({"ok": True, "q": course, "title": page.title()}))
        else:
            page.goto("https://atlas.ai.umich.edu/", wait_until="domcontentloaded")
            print(json.dumps({"ok": True, "title": page.title()}))
        b.close()

if __name__ == "__main__":
    main()
