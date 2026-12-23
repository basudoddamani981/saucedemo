from playwright.sync_api import sync_playwright

def generate_auth():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)

        page = browser.new_page()

        page.goto("https://www.saucedemo.com/")

        page.locator("#user-name").fill("standard_user")
        page.locator("#password").fill("secret_sauce")
        page.locator("#login-button").click()

        page.wait_for_url("**/inventory.html")

        page.context.storage_state(path="auth.json")

        browser.close()

if __name__ == "__main__":
    generate_auth()