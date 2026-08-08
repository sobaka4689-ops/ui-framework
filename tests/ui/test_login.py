import pytest
from playwright.sync_api import expect

from config.settings import EMAIL, PASSWORD
from pages.login_page import LoginPage


def test_successful_login(page):
    login = LoginPage(page)

    login.open()
    login.login(EMAIL, PASSWORD)

    assert login.get_error_message() is None
    assert login.is_logged_in()


@pytest.mark.parametrize(
    "email, password, expected",
    [
        ("wrong@test.com", "welcome01", "Invalid email or password"),
        ("customer@practicesoftwaretesting.com", "wrongpass", "Invalid email or password"),
        ("", "welcome01", "Email is required"),
        ("customer@practicesoftwaretesting.com", "", "Password is required"),
        ("", "", "Email is required"),
    ],
)
def test_invalid_login(page, email, password, expected):
    login = LoginPage(page)

    login.open()
    login.login(email, password)

    assert login.get_error_message() == expected
    assert not login.is_logged_in() 