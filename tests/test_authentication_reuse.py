from playwright.sync_api import expect


def test_inventory_already_logged_in(logged_in_page):
    logged_in_page.goto("https://www.saucedemo.com/inventory.html")
    expect(logged_in_page.locator(".title")).to_have_text("Products")


def test_cart_already_logged_in(logged_in_page):
    logged_in_page.goto("https://www.saucedemo.com/cart.html")
    expect(logged_in_page.locator(".title")).to_have_text("Your Cart")