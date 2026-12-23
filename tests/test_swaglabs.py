from playwright.sync_api import Page, expect

from pages.login_page import LoginPage
from pages.home_page import HomePage


def test_example(page: Page) -> None:

    login_page = LoginPage(page)
    home_page = HomePage(page)

    page.goto("https://www.saucedemo.com/")

    # Login
    login_page.enter_username("standard_user")
    login_page.enter_password("secret_sauce")
    login_page.click_login()

    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )

    # Verify buttons
    home_page.is_sort_button_visible()
    home_page.is_cart_button_visible()

    # Sort products
    home_page.sort_price_low_to_high()
    home_page.verify_price_low_to_high()

    # Add first product
    home_page.add_or_remove_item_from_cart(
        "Test.allTheThings() T-Shirt (Red)"
    )

    # Add second product
    home_page.add_or_remove_item_from_cart(
        "Sauce Labs Backpack"
    )

    # Open cart
    home_page.open_cart()

    # Complete checkout
    home_page.checkout()