from api.auth_api import AuthApi
from api.cart_api import CartApi
from config.settings import EMAIL, PASSWORD


def get_auth_token():
    auth = AuthApi()

    response = auth.login(EMAIL, PASSWORD)

    assert response.status_code == 200

    return response.json()["access_token"]


def test_get_cart():
    token = get_auth_token()
    cart = CartApi(token)

    response = cart.get_cart("1")

    assert response.status_code in (200, 401, 403, 404)


def test_create_cart():
    token = get_auth_token()
    cart = CartApi(token)

    product_data = {
        "product_id": "01HHJC7RERZ0M3VDGS6X9HM33A",
        "quantity": 1
    }

    response = cart.create_cart(product_data)

    assert response.status_code == 201

    cart_id = response.json()["id"]

    assert cart_id


def test_update_quantity():
    token = get_auth_token()
    cart = CartApi(token)

    product_id = "01HHJC7RERZ0M3VDGS6X9HM33A"

    response = cart.update_quantity(
        "1",
        product_id,
        3
    )

    assert response.status_code in (200, 204, 404)


def test_delete_cart():
    token = get_auth_token()
    cart = CartApi(token)

    response = cart.delete_cart("1")

    assert response.status_code in (200, 204, 400, 401, 403, 404)