import pytest
from playwright.sync_api import expect, sync_playwright

from config.settings import BASE_URL, EMAIL, PASSWORD
from pages.login_page import LoginPage


@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()

        page.goto(BASE_URL)

        yield page

        context.close()
        browser.close()


@pytest.fixture
def logged_user(page):
    login = LoginPage(page)

    login.open()
    login.login(EMAIL, PASSWORD)

    expect(page).to_have_url(
        f"{BASE_URL}/account",
        timeout=10000
    )

    return page


