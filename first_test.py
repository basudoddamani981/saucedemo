from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(
        headless=False
    )  # headless=False shows the browser window
    page = browser.new_page()
    page.goto("https://www.google.com")
    print(page.title())  # prints "Google"
    page.wait_for_timeout(5000)  # keep the window open for 5 seconds
    browser.close()
