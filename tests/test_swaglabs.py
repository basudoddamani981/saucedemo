from playwright.sync_api import Page, expect
from pages import home_page
from pages.login_page import LoginPage
from pages.home_page import HomePage

def test_example(page: Page) -> None:

    login_page = LoginPage(page)
    home_page = HomePage(page)

    page.goto("https://www.saucedemo.com/")

    login_page.enter_username("standard_user")
    login_page.enter_password("secret_sauce")
    login_page.click_login()

    expect(page).to_have_url(
        "https://www.saucedemo.com/inventory.html"
    )

    home_page.is_sort_button_visible()
    home_page.is_cart_button_visible()

#sort the items by price low to high
    home_page.sort_price_low_to_high()
    home_page.verify_price_low_to_high()
    
#add to cart
    home_page.add_or_remove_item_from_cart(
    "Test.allTheThings() T-Shirt (Red)"
)
    home_page.add_or_remove_item_from_cart(
    "Sauce Labs Backpack"
)
    home_page.add_or_remove_item_from_cart(
        "Test.allTheThings() T-Shirt (Red)")
    
    