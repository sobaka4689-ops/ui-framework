import requests

from config.settings import API_BASE_URL


class CartApi:
    def __init__(self, token=None):
        self.base_url = API_BASE_URL
        self.cart_url = f"{self.base_url}/carts"

        self.headers = {}

        if token:
            self.headers["Authorization"] = f"Bearer {token}"

    def create_cart(self, product_data):
        return requests.post(
            self.cart_url,
            json=product_data,
            headers=self.headers
        )

    def add_item(self, cart_id, product_id, quantity):
        return requests.post(
            f"{self.cart_url}/{cart_id}",
            json={
                "product_id": product_id,
                "quantity": quantity
            },
            headers=self.headers
        )

    def get_cart(self, cart_id):
        return requests.get(
            f"{self.cart_url}/{cart_id}",
            headers=self.headers
        )

    def update_quantity(self, cart_id, product_id, quantity):
        return requests.put(
            f"{self.cart_url}/{cart_id}/product/quantity",
            json={
                "product_id": product_id,
                "quantity": quantity
            },
            headers=self.headers
        )

    def delete_cart(self, cart_id):
        return requests.delete(
            f"{self.cart_url}/{cart_id}",
            headers=self.headers
        )
