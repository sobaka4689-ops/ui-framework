from pages.home_page import HomePage
from pages.product_page import ProductPage
import pytest

def test_product_name(logged_user):
    home = HomePage(logged_user)
    product = ProductPage(logged_user)

    home.open()
    home.open_product("Hammer")

    assert product.get_name() == "Hammer"


def test_product_price_and_name(logged_user):
    home = HomePage(logged_user)
    product = ProductPage(logged_user)

    home.open()

    added_product = home.open_random_product()

    price = product.get_price()
    name = product.get_name()

    assert added_product["price"] == price
    assert added_product["name"] == name


def test_product_description(logged_user):
    home = HomePage(logged_user)
    product = ProductPage(logged_user)

    home.open()
    home.open_random_product()

    description = product.get_description()

    assert description != ""


def test_add_to_cart(logged_user):
    home = HomePage(logged_user)
    product = ProductPage(logged_user)

    home.open()
    home.open_product("Hammer")

    product.add_to_cart()

    home.open()
    logged_user.pause()
    assert home.get_cart_quantity() == 1


def test_out_of_stock(logged_user):
    home = HomePage(logged_user)
    product = ProductPage(logged_user)

    home.open()
    home.open_product("Long Nose Pliers")

    assert product.is_out_of_stock()


def test_increase_quantity(logged_user):
    home = HomePage(logged_user)
    product = ProductPage(logged_user)

    home.open()
    home.open_product("Hammer")

    product.increase_quantity()

    assert product.get_quantity() == 2

@pytest.mark.flaky
def test_decrease_quantity(logged_user):
    home = HomePage(logged_user)
    product = ProductPage(logged_user)

    home.open()
    home.open_product("Hammer")

    product.increase_quantity()
    product.decrease_quantity()

    assert product.get_quantity() == 1

    



    


