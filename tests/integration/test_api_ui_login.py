from api.auth_api import AuthApi
from config.settings import EMAIL, PASSWORD
from pages.login_page import LoginPage


def test_api_credentials_work_in_ui(page):
    auth_api = AuthApi()

    response = auth_api.login(EMAIL, PASSWORD)

    assert response.status_code == 200

    login = LoginPage(page)

    login.open()
    login.login(EMAIL, PASSWORD)

    assert login.is_logged_in()