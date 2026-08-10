import requests
from pages.cart_page import CartPage
from api.auth_api import AuthApi
from api.products_api import ProductsApi
from config.settings import EMAIL, PASSWORD
from pages.home_page import HomePage
from pages.product_page import ProductPage
from api.cart_api import CartApi


def get_auth_token():
    auth = AuthApi()

    response = auth.login(EMAIL, PASSWORD)

    assert response.status_code == 200

    token = response.json()["access_token"]

    print("TOKEN:", token[:20] + "...")

    return token


def test_api_product_matches_ui(page):
    products_api = ProductsApi()


    response = products_api.get_products()

    assert response.status_code == 200

    product = response.json()["data"][0]

    product_name = product["name"]
    product_price = product["price"]
    product_description = product["description"]

    home = HomePage(page)
    product_page = ProductPage(page)

    home.open()

    assert home.search_product(product_name)
    assert home.open_product(product_name)

    assert product_page.get_name() == product_name
    assert product_page.get_price() == product_price
    assert product_page.get_description() == product_description


def test_api_updated_product_is_visible_in_ui(page):
    token = get_auth_token()
    products_api = ProductsApi(token)

    response = products_api.get_products()

    assert response.status_code == 200

    product = response.json()["data"][0]
    product_id = product["id"]

    updated_name = "Updated Integration Product"
    updated_description = "Updated integration product description"
    updated_price = 149.99

    product_data = {
        "name": updated_name,
        "description": updated_description,
        "price": updated_price,
        "category_id": product["category"]["id"]
    }

    response = products_api.update_product(
        product_id,
        product_data
    )

    assert response.status_code in (200, 204)

    verify_response = products_api.get_product(product_id)

    assert verify_response.status_code == 200

    updated_product = verify_response.json()

    assert updated_product["name"] == updated_name
    assert updated_product["price"] == updated_price

    home = HomePage(page)

    home.open()

    assert home.search_product(updated_name)
    assert home.open_product(updated_name)

    product_page = ProductPage(page)

    assert product_page.get_name() == updated_name
    assert product_page.get_price() == updated_price








