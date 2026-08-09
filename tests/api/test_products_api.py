from api.auth_api import AuthApi
from api.products_api import ProductsApi
from config.settings import EMAIL, PASSWORD


def get_auth_token():
    auth = AuthApi()

    response = auth.login(EMAIL, PASSWORD)

    assert response.status_code == 200

    return response.json()["access_token"]

def test_get_products():
    products = ProductsApi()

    response = products.get_products()

    assert response.status_code == 200
    assert isinstance(response.json(), dict)


def test_get_product():
    products = ProductsApi()

    response = products.get_products()
    product_id = response.json()["data"][0]["id"]

    response = products.get_product(product_id)

    assert response.status_code == 200
    assert response.json()["id"] == product_id


def test_create_product():
    token = get_auth_token()
    products = ProductsApi(token)

    response = products.get_products()
    product = response.json()["data"][0]

    product_data = {
        "name": "Test Product",
        "description": "Test product description",
        "price": 99.99,
        "category_id": product["category"]["id"],
        "brand_id": product["brand"]["id"],
        "product_image_id": product["product_image"]["id"],
        "is_location_offer": False,
        "is_rental": False
    }

    response = products.create_product(product_data)

    assert response.status_code in (200, 201)
    assert response.json()["name"] == product_data["name"]


def test_update_product():
    token = get_auth_token()
    products = ProductsApi(token)

    response = products.get_products()
    product = response.json()["data"][0]
    product_id = product["id"]

    product_data = {
        "name": "Updated Product",
        "description": "Updated product description",
        "price": 149.99,
        "category_id": product["category"]["id"],
        "brand_id": product["brand"]["id"],
        "product_image_id": product["product_image"]["id"],
        "is_location_offer": product["is_location_offer"],
        "is_rental": product["is_rental"]
    }

    response = products.update_product(product_id, product_data)

    assert response.status_code in (200, 204)


def test_delete_product_forbidden():
    token = get_auth_token()
    products = ProductsApi(token)

    response = products.get_products()
    product_id = response.json()["data"][0]["id"]

    response = products.delete_product(product_id)

    assert response.status_code == 403
