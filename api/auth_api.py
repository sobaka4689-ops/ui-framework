import requests

from config.settings import API_BASE_URL


class AuthApi:
    def __init__(self):
        self.base_url = API_BASE_URL
        self.login_url = f"{self.base_url}/users/login"

    def login(self, email, password):
        response = requests.post(
            self.login_url,
            json={
                "email": email,
                "password": password
            }
        )

        return response