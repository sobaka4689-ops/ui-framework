import requests

from config.settings import API_BASE_URL


class ProductsApi:
    def __init__(self, token=None):
        self.base_url = API_BASE_URL
        self.products_url = f"{self.base_url}/products"

        self.headers = {}

        if token:
            self.headers["Authorization"] = f"Bearer {token}"

    def get_products(self):
        response = requests.get(
            self.products_url,
            headers=self.headers
        )

        return response

    def get_product(self, product_id):
        response = requests.get(
            f"{self.products_url}/{product_id}",
            headers=self.headers
        )

        return response

    def create_product(self, product_data):
        response = requests.post(
            self.products_url,
            json=product_data,
            headers=self.headers
        )

        return response

    def update_product(self, product_id, product_data):
        response = requests.put(
            f"{self.products_url}/{product_id}",
            json=product_data,
            headers=self.headers
        )

        return response

    def delete_product(self, product_id):
        response = requests.delete(
            f"{self.products_url}/{product_id}",
            headers=self.headers
        )

        return response