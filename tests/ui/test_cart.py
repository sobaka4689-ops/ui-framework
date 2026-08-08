from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_added_product_is_displayed(logged_user):
    cart = CartPage(logged_user)
    home = HomePage(logged_user)
    product = ProductPage(logged_user)

    home.open()
    home.open_product("Hammer")

    product.add_to_cart()

    cart.open()

    product_in_cart = cart.get_products()

    assert product_in_cart[0]["name"] == "Hammer"
    assert product_in_cart[0]["quantity"] == 1
    assert len(product_in_cart) == 1


def test_cart_total(logged_user):
    cart = CartPage(logged_user)
    home = HomePage(logged_user)
    product = ProductPage(logged_user)

    home.open()
    home.open_product("Hammer")
    product.add_to_cart()

    home.open()
    home.open_product("Pliers")
    product.add_to_cart()

    cart.open()

    product_in_cart = cart.get_products()


    assert (
        product_in_cart[0]["price"] * product_in_cart[0]["quantity"]
        == product_in_cart[0]["total"]
    )
    assert (
        cart.get_cart_total()
        == product_in_cart[0]["total"] + product_in_cart[1]["total"]
    )


def test_remove_product(logged_user):
    cart = CartPage(logged_user)
    home = HomePage(logged_user)
    product = ProductPage(logged_user)

    home.open()
    home.open_product("Hammer")

    product.add_to_cart()

    cart.open()

    cart.remove_product_by_name("Hammer")
    logged_user.pause()

    assert cart.is_empty()


def test_remove_all_products(logged_user):
    cart = CartPage(logged_user)
    home = HomePage(logged_user)
    product = ProductPage(logged_user)

    home.open()
    home.open_product("Hammer")
    product.add_to_cart()

    home.open()
    home.open_product("Pliers")
    product.add_to_cart()

    cart.open()

    cart.remove_all_products()

    logged_user.wait_for_load_state("networkidle")

    assert cart.is_empty()


def test_change_quantity(logged_user):
    cart = CartPage(logged_user)
    home = HomePage(logged_user)
    product = ProductPage(logged_user)

    home.open()
    home.open_product("Hammer")

    product.add_to_cart()

    added_quantity = product.get_quantity()

    cart.open()

    cart.change_quantity("Hammer", "3")

    assert cart.get_quantity("Hammer") == 3
    assert cart.get_quantity("Hammer") != added_quantity


def test_checkout(logged_user):
    cart = CartPage(logged_user)
    home = HomePage(logged_user)
    product = ProductPage(logged_user)
    checkout = CheckoutPage(logged_user)

    home.open()
    home.open_product("Hammer")

    product.add_to_cart()

    cart.open()

    cart.procced_to_checkout()

    assert checkout.is_checkout()


