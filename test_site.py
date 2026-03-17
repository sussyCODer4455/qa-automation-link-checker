from urllib.parse import urljoin
from playwright.sync_api import sync_playwright
import time

URL = "https://primeschoolgear.infinityfreeapp.com/"  # your site

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)

    context = browser.new_context(ignore_https_errors=True)
    page = context.new_page()

    # Measure load time
    start = time.time()
    page.goto(URL)
    end = time.time()

    print("Page title:", page.title())
    print("Load time:", round(end - start, 2), "seconds")

    # Get all links
    links = page.locator("a")
    count = links.count()
    print("Total links found:", count)

    # Check first 10 links
    for i in range(min(10, count)):
        href = links.nth(i).get_attribute("href")
        print("\nChecking:", href)

        try:
            if href and not href.startswith("#"):
                if href.startswith("http"):
                    page.goto(href)
                else:
                    full_url = urljoin(URL, href)
                    page.goto(full_url)
                print("→ OK")
            else:
                print("→ Skipped (internal link)")
        except:
            print("→ Broken")

    browser.close()