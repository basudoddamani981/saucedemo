from playwright.sync_api import Page, expect

def test_inventory(browser):
    context = browser.new_context(storage_state="auth.json")

    page = context.new_page()

    page.goto("https://www.saucedemo.com/inventory.html")

    expect(page.locator(".title")).to_have_text("Products")

    context.close()