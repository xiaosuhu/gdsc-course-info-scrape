import json
import sys
import time
import re
import pandas as pd
from playwright.sync_api import sync_playwright

AUTH = "auth_atlas.json"

def to_code(course_id):
    """Turn 'ASTRO 416' → 'ASTRO416'"""
    return "".join(str(course_id).upper().split())

def find_course_url(page, course_code):
    """Use ATLAS search to find canonical URL like /courses/ASTRO416/2570/"""
    page.goto(f"https://atlas.ai.umich.edu/search?q={course_code}", wait_until="domcontentloaded")
    links = page.locator('a[href^="/courses/"]').all()
    for a in links:
        href = a.get_attribute("href") or ""
        if course_code in href.upper():
            return "https://atlas.ai.umich.edu" + href
    return None

def parse_course(page):
    """Extract title, credits, and description (rough but works)."""
    title = ""
    credits = ""
    desc = ""
    try:
        title = page.locator("h1, h2").first.inner_text().strip()
    except:
        pass

    try:
        content = page.content()
        m = re.search(r"(?i)credits[^0-9]*([0-9]+(?:\.[0-9]+)?)", content)
        if m:
            credits = float(m.group(1))
    except:
        pass

    try:
        # Grab text from main section; truncate if too long
        desc = page.locator("main").inner_text()[:1200]
    except:
        pass

    return title, credits, desc

def scrape(input_csv, output_csv):
    df = pd.read_csv(input_csv)
    rows = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        ctx = browser.new_context(storage_state=AUTH)
        page = ctx.new_page()

        for _, row in df.iterrows():
            cid = str(row["Course_ID"])
            ctitle = str(row.get("Course_Title", ""))
            code = to_code(cid)
            rec = {
                "Course_ID": cid,
                "Course_Title": ctitle,
                "Canonical_URL": "",
                "Credits": "",
                "Description": "",
                "Error": ""
            }

            try:
                url = find_course_url(page, code)
                if not url:
                    rec["Error"] = "Not found via search"
                else:
                    rec["Canonical_URL"] = url
                    page.goto(url, wait_until="domcontentloaded")
                    title, credits, desc = parse_course(page)
                    rec["Course_Title_Scraped"] = title
                    rec["Credits"] = credits
                    rec["Description"] = desc
                time.sleep(0.5)  # gentle throttle
            except Exception as e:
                rec["Error"] = repr(e)
            rows.append(rec)

        browser.close()

    out = pd.DataFrame(rows)
    out.to_csv(output_csv, index=False)
    print(f"✅ Saved {len(out)} courses to {output_csv}")

if __name__ == "__main__":
    # Example usage: python scrape_atlas.py courses.csv courses_filled.csv
    if len(sys.argv) < 3:
        print("Usage: python scrape_atlas.py input.csv output.csv")
        sys.exit(1)
    scrape(sys.argv[1], sys.argv[2])
