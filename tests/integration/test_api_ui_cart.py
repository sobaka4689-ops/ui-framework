import pytest

from api.products_api import ProductsApi
from api.cart_api import CartApi
from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.cart_page import CartPage

def test_product_can_be_added_to_cart_via_ui(page):
    products_api = ProductsApi()


    response = products_api.get_products()

    assert response.status_code == 200

    product = response.json()["data"][0]
    product_name = product["name"]

    home = HomePage(page)
    product_page = ProductPage(page)
    cart = CartPage(page)

    home.open()

    assert home.search_product(product_name)
    assert home.open_product(product_name)
    assert product_page.get_name() == product_name

    product_page.add_to_cart()

    cart.open()

    products = cart.get_products()

    cart_product = next(
        product
        for product in products
        if product["name"] == product_name
    )

    assert cart_product["name"] == product_name
    assert cart_product["quantity"] == 1

def test_cart_quantity_updated_in_api_after_ui_change(page):
    products_api = ProductsApi()


    response = products_api.get_products()

    assert response.status_code == 200

    product = response.json()["data"][0]
    product_name = product["name"]

    home = HomePage(page)
    product_page = ProductPage(page)
    cart = CartPage(page)

    home.open()

    assert home.search_product(product_name)
    assert home.open_product(product_name)

    assert product_page.get_name() == product_name

    product_page.add_to_cart()

    cart_id = page.evaluate(
        "() => sessionStorage.getItem('cart_id')"
    )

    assert cart_id

    cart.open()

    cart.change_quantity(product_name, "3")

    ui_quantity = cart.get_quantity(product_name)

    assert ui_quantity == 3

    cart_api = CartApi()

    response = cart_api.get_cart(cart_id)

    assert response.status_code == 200

    cart_data = response.json()

    api_product = next(
        item
        for item in cart_data["cart_items"]
        if item["product"]["name"] == product_name
    )

    assert api_product["quantity"] == 3

def test_product_can_be_removed_from_cart_via_ui(page):
    products_api = ProductsApi()


    response = products_api.get_products()

    assert response.status_code == 200

    product = response.json()["data"][0]
    product_name = product["name"]

    home = HomePage(page)
    product_page = ProductPage(page)
    cart = CartPage(page)

    home.open()

    assert home.search_product(product_name)
    assert home.open_product(product_name)
    assert product_page.get_name() == product_name

    product_page.add_to_cart()

    cart.open()

    products = cart.get_products()

    assert any(
        product["name"] == product_name
        for product in products
    )

    assert cart.remove_product_by_name(product_name)

    assert cart.is_empty()

def test_cart_total_updates_after_quantity_change(page):
    products_api = ProductsApi()

    response = products_api.get_products()

    assert response.status_code == 200

    product = response.json()["data"][0]
    product_name = product["name"]
    product_price = product["price"]

    home = HomePage(page)
    product_page = ProductPage(page)
    cart = CartPage(page)

    home.open()

    assert home.search_product(product_name)
    assert home.open_product(product_name)
    assert product_page.get_name() == product_name

    product_page.add_to_cart()

    cart.open()

    cart.change_quantity(product_name, "3")

    product = next(
        product
        for product in cart.get_products()
        if product["name"] == product_name
    )

    expected_total = product_price * 3

    assert product["quantity"] == 3
    assert product["total"] == pytest.approx(expected_total)

def test_removed_product_is_absent_in_api_cart(page):
    products_api = ProductsApi()

    response = products_api.get_products()

    assert response.status_code == 200

    product = response.json()["data"][0]
    product_name = product["name"]

    home = HomePage(page)
    product_page = ProductPage(page)
    cart = CartPage(page)

    home.open()

    assert home.search_product(product_name)
    assert home.open_product(product_name)
    assert product_page.get_name() == product_name

    product_page.add_to_cart()

    cart_id = page.evaluate(
        "() => sessionStorage.getItem('cart_id')"
    )

    assert cart_id

    cart.open()

    assert cart.remove_product_by_name(product_name)

    assert cart.is_empty()

    cart_api = CartApi()

    response = cart_api.get_cart(cart_id)

    assert response.status_code == 200

    cart_data = response.json()

    assert all(
        item["product"]["name"] != product_name
        for item in cart_data["cart_items"]
    )

def test_all_products_can_be_removed_from_cart(page):
    products_api = ProductsApi()


    response = products_api.get_products()

    assert response.status_code == 200

    product = response.json()["data"][0]
    product_name = product["name"]

    home = HomePage(page)
    product_page = ProductPage(page)
    cart = CartPage(page)

    home.open()

    assert home.search_product(product_name)
    assert home.open_product(product_name)

    product_page.add_to_cart()

    cart.open()

    assert not cart.is_empty()

    cart.remove_all_products()

    assert cart.is_empty()







