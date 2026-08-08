from pages.home_page import HomePage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
import pytest

def prepare_checkout(logged_user):
    home = HomePage(logged_user)
    product = ProductPage(logged_user)
    cart = CartPage(logged_user)
    checkout = CheckoutPage(logged_user)

    home.open()
    home.open_product("Hammer")
    product.add_to_cart()

    cart.open()
    cart.procced_to_checkout()
    checkout.open()

    return checkout

@pytest.mark.flaky
def test_billing_address(logged_user):
    checkout = prepare_checkout(logged_user)

    checkout.fill_billing_address(
        "Ukraine",
        "79000",
        "12",
        "Shevchenko",
        "Lviv",
        "Lvivska"
    )

    checkout.continue_checkout()

    assert checkout.is_building_adress_successful()

@pytest.mark.flaky
def test_bank_transfer(logged_user):
    checkout = prepare_checkout(logged_user)

    checkout.fill_billing_address(
        "Ukraine",
        "79000",
        "12",
        "Shevchenko",
        "Lviv",
        "Lvivska"
    )

    checkout.continue_checkout()

    assert checkout.is_building_adress_successful()

    checkout.select_payment_method("Bank Transfer")

    checkout.fill_bank_transfer(
        "Monobank",
        "Dmytro Kavun",
        "123456789"
    )

    checkout.confirm()

    assert checkout.is_order_successful()

@pytest.mark.flaky
def test_credit_card(logged_user):
    checkout = prepare_checkout(logged_user)

    checkout.fill_billing_address(
        "Ukraine",
        "79000",
        "12",
        "Shevchenko",
        "Lviv",
        "Lvivska"
    )

    checkout.continue_checkout()

    assert checkout.is_building_adress_successful()

    checkout.select_payment_method("Credit Card")

    checkout.fill_credit_card(
        "4111-1111-1111-1111",
        "12/2030",
        "123",
        "Dmytro Kavun"
    )

    checkout.confirm()

    assert checkout.is_order_successful()

def test_cash_on_delivery(logged_user):
    checkout = prepare_checkout(logged_user)

    checkout.fill_billing_address(
        "Ukraine",
        "79000",
        "12",
        "Shevchenko",
        "Lviv",
        "Lvivska"
    )

    checkout.continue_checkout()

    assert checkout.is_building_adress_successful()

    checkout.select_payment_method("Cash on Delivery")

    checkout.confirm()

    assert checkout.is_order_successful()

@pytest.mark.flaky
def test_buy_now_pay_later(logged_user):
    checkout = prepare_checkout(logged_user)

    checkout.fill_billing_address(
        "Ukraine",
        "79000",
        "12",
        "Shevchenko",
        "Lviv",
        "Lvivska"
    )

    checkout.continue_checkout()

    assert checkout.is_building_adress_successful()

    checkout.select_payment_method("Buy Now Pay Later")

    checkout.fill_buy_now_pay_later("3")

    checkout.confirm()

    assert checkout.is_order_successful()

@pytest.mark.flaky
def test_gift_card(logged_user):
    checkout = prepare_checkout(logged_user)

    checkout.fill_billing_address(
        "Ukraine",
        "79000",
        "12",
        "Shevchenko",
        "Lviv",
        "Lvivska"
    )

    checkout.continue_checkout()

    assert checkout.is_building_adress_successful()

    checkout.select_payment_method("Gift Card")

    checkout.fill_gift_card(
        "1234567890123456",
        "1234"
    )

    checkout.confirm()

    assert checkout.is_order_successful()


