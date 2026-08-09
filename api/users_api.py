import requests

from config.settings import API_BASE_URL


class UsersApi:
    def __init__(self, token=None):
        self.base_url = API_BASE_URL
        self.users_url = f"{self.base_url}/users"

        self.headers = {}

        if token:
            self.headers["Authorization"] = f"Bearer {token}"

    def get_users(self):
        response = requests.get(
            self.users_url,
            headers=self.headers
        )

        return response

    def get_user(self, user_id):
        response = requests.get(
            f"{self.users_url}/{user_id}",
            headers=self.headers
        )

        return response