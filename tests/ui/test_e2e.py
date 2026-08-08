from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.login_page import LoginPage
from pages.checkout_page import CheckoutPage
import pytest

def test_guest_can_add_product_to_cart(page):
    home = HomePage(page)
    product = ProductPage(page)
    cart = CartPage(page)

    home.open()

    assert not home.is_logged_in()

    home.open_product("Hammer")

    assert not product.is_out_of_stock()

    product.add_to_cart()

    cart.open()

    cart_products = cart.get_products()

    assert len(cart_products) == 1
    assert cart_products[0]["name"] == "Hammer"
    assert cart_products[0]["quantity"] == 1

@pytest.mark.flaky
def test_guest_cannot_checkout(page):
    home = HomePage(page)
    product = ProductPage(page)
    cart = CartPage(page)
    login = LoginPage(page)

    home.open()

    assert not home.is_logged_in()

    home.open_product("Hammer")

    product.add_to_cart()

    cart.open()
    cart.procced_to_checkout()

    assert login.is_login_button_visible()


def test_full_purchase_flow(logged_user):
    home = HomePage(logged_user)
    product = ProductPage(logged_user)
    cart = CartPage(logged_user)
    checkout = CheckoutPage(logged_user)

    home.open()

    home.search_product("Hammer")
    home.open_product("Hammer")

    product.increase_quantity()
    product.add_to_cart()

    cart.open()

    cart_products = cart.get_products()

    assert cart_products[0]["quantity"] == 2
    assert cart.get_cart_total() > 0

    cart.procced_to_checkout()

    checkout.open()

    checkout.fill_billing_address(
        "Ukraine",
        "79000",
        "12",
        "Shevchenko",
        "Lviv",
        "Lvivska",
    )

    checkout.continue_checkout()

    checkout.select_payment_method("Credit Card")

    checkout.fill_credit_card(
        "4111-1111-1111-1111",
        "12/2030",
        "123",
        "Dmytro Kavun",
    )

    checkout.confirm()

    assert checkout.is_order_successful()


def test_search_buy(logged_user):
    home = HomePage(logged_user)
    product = ProductPage(logged_user)
    cart = CartPage(logged_user)
    checkout = CheckoutPage(logged_user)

    home.open()

    home.search_product("Pliers")
    home.open_product("Pliers")

    product.add_to_cart()

    cart.open()

    cart_products = cart.get_products()

    assert cart_products[0]["name"] == "Pliers"

    cart.procced_to_checkout()

    checkout.open()

    checkout.fill_billing_address(
        "Ukraine",
        "79000",
        "12",
        "Shevchenko",
        "Lviv",
        "Lvivska",
    )

    checkout.continue_checkout()

    checkout.select_payment_method("Cash on Delivery")

    checkout.confirm()

    assert checkout.is_order_successful()