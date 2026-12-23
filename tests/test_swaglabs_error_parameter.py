import pytest
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage


def test_valid_login(page: Page) -> None:
    login_page = LoginPage(page)

    page.goto("https://www.saucedemo.com/")
    login_page.enter_username("standard_user")
    login_page.enter_password("secret_sauce")
    login_page.click_login()

    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")


@pytest.mark.parametrize("username, password, message", [
    ("locked_out_user", "secret_sauce", "this user has been locked out"),
    ("standard_user", "wrong_pass", "Username and password do not match"),
    ("", "secret_sauce", "Username is required"),
    ("standard_user", "", "Password is required"),
])
def test_invalid_login(page: Page, username, password, message) -> None:
    login_page = LoginPage(page)

    page.goto("https://www.saucedemo.com/")
    login_page.enter_username(username)
    login_page.enter_password(password)
    login_page.click_login()

    expect(login_page.error).to_contain_text(message)
    expect(page).to_have_url("https://www.saucedemo.com/")