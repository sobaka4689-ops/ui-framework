from api.auth_api import AuthApi
from api.users_api import UsersApi
from config.settings import EMAIL, PASSWORD


def get_auth_token():
    auth = AuthApi()

    response = auth.login(EMAIL, PASSWORD)

    assert response.status_code == 200

    return response.json()["access_token"]


def test_get_users_forbidden():
    token = get_auth_token()
    users = UsersApi(token)

    response = users.get_users()

    assert response.status_code == 403
    assert response.json()["message"] == "Forbidden"
