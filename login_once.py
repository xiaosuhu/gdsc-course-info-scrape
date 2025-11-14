from playwright.sync_api import sync_playwright

AUTH_STATE = "auth_atlas.json"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)  # show the login window
    ctx = browser.new_context()
    page = ctx.new_page()

    page.goto("https://atlas.ai.umich.edu/")
    # ⬇️ Do your UM login manually in the opened window (Duo, etc.)
    # page.wait_for_timeout(60000)  # give yourself time, increase if needed
    print("🟢 Log in manually, then press ENTER here when done (do NOT close the browser).")

    input()

    ctx.storage_state(path=AUTH_STATE)
    print("✅ Saved to", AUTH_STATE)
    
    # quick sanity check you’re “in” (e.g., search page loads without redirect)
    # page.goto("https://atlas.ai.umich.edu/search?q=DATA")
    # page.wait_for_selector("input[placeholder='Search']")

    browser.close()
