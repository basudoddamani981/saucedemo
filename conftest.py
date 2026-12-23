import pytest
from pathlib import Path
from pages.login_page import LoginPage

AUTH_FILE = Path("auth/auth.json")


@pytest.fixture(scope="session")
def auth_state(browser):
    """Log in ONCE, save cookies/storage to a file."""
    AUTH_FILE.parent.mkdir(exist_ok=True)

    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.saucedemo.com/")

    login_page = LoginPage(page)
    login_page.enter_username("standard_user")
    login_page.enter_password("secret_sauce")
    login_page.click_login()

    page.wait_for_url("**/inventory.html")
    context.storage_state(path=AUTH_FILE)
    context.close()
    return str(AUTH_FILE)


@pytest.fixture
def logged_in_page(browser, auth_state):
    """A fresh page that starts already logged in."""
    context = browser.new_context(storage_state=auth_state)
    page = context.new_page()
    yield page
    context.close()