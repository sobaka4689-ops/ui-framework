from config.settings import EMAIL, PASSWORD
from api.auth_api import AuthApi


def test_successful_login():
    auth = AuthApi()

    response = auth.login(EMAIL, PASSWORD)

    assert response.status_code == 200
    assert response.json()["access_token"]