from playwright.sync_api import expect


class CheckoutPage:
    def __init__(self, page):
        self.page = page

        self.proceed_to_checkout = self.page.locator('[data-test="proceed-2"]')
        self.billing_adress_header = self.page.get_by_role("heading", name="Billing Address")
        self.payment_header = self.page.get_by_role("heading", name="Payment")

        self.country_select = self.page.locator('[data-test="country"]')
        self.postcode = self.page.locator('[data-test="postal_code"]')
        self.house_number = self.page.locator('[data-test="house_number"]')
        self.street = self.page.locator('[data-test="street"]')
        self.city = self.page.locator('[data-test="city"]')
        self.state = self.page.locator('[data-test="state"]')

        self.continue_checkout_button = self.page.locator('[data-test="proceed-3"]')

        self.payment_method_select = self.page.locator('[data-test="payment-method"]')

        self.bank_name = self.page.locator('[data-test="bank_name"]')
        self.account_name = self.page.locator('[data-test="account_name"]')
        self.account_number = self.page.locator('[data-test="account_number"]')

        self.credit_card_number = self.page.locator('[data-test="credit_card_number"]')
        self.expiration_date = self.page.locator('[data-test="expiration_date"]')
        self.cvv = self.page.locator('[data-test="cvv"]')
        self.card_holder_name = self.page.locator('[data-test="card_holder_name"]')

        self.installments = self.page.locator('[data-test="monthly_installments"]')

        self.gift_card_number = self.page.locator('[data-test="gift_card_number"]')
        self.validation_code = self.page.locator('[data-test="validation_code"]')

        self.confirm_button = self.page.locator('[data-test="finish"]')

        self.payment_success_message = self.page.locator('[data-test="payment-success-message"]')

    def is_checkout(self):
        return self.proceed_to_checkout.is_visible()

    def open(self):
        self.proceed_to_checkout.click()
        expect(self.billing_adress_header).to_be_visible()

    def select_country(self, country):
        expect(self.country_select).to_be_visible()
        self.country_select.select_option(country)

    def fill_postcode(self, postcode):
        expect(self.postcode).to_be_visible()
        self.postcode.fill(postcode)

    def fill_house_number(self, house_number):
        expect(self.house_number).to_be_visible()
        self.house_number.fill(house_number)

    def fill_street(self, street):
        expect(self.street).to_be_visible()
        self.street.fill(street)

    def fill_city(self, city):
        expect(self.city).to_be_visible()
        self.city.fill(city)

    def fill_state(self, state):
        expect(self.state).to_be_visible()
        self.state.fill(state)

    def fill_billing_address(
        self,
        country,
        postcode,
        house_number,
        street,
        city,
        state,
    ):
        self.select_country(country)
        self.fill_postcode(postcode)
        self.fill_house_number(house_number)
        self.fill_street(street)
        self.fill_city(city)
        self.fill_state(state)

    def continue_checkout(self):        
        self.continue_checkout_button.click()

    def select_payment_method(self, method):
        self.payment_method_select.select_option(method)

    def fill_bank_transfer(self, bank_name, account_name, account_number):
        self.bank_name.fill(bank_name)
        self.account_name.fill(account_name)
        self.account_number.fill(account_number)

    def fill_credit_card(
        self,
        credit_card_number,
        expiration_date,
        cvv,
        card_holder_name,
    ):
        self.credit_card_number.fill(credit_card_number)
        self.expiration_date.fill(expiration_date)
        self.cvv.fill(cvv)
        self.card_holder_name.fill(card_holder_name)

    def fill_buy_now_pay_later(self, installments):
        self.installments.select_option(installments)

    def fill_gift_card(self, gift_card_number, validation_code):
        self.gift_card_number.fill(gift_card_number)
        self.validation_code.fill(validation_code)

    def confirm(self):
        expect(self.confirm_button).to_be_visible()
        self.confirm_button.click()

    def is_order_successful(self):
        try:
            expect(self.payment_success_message).to_be_visible()
            return True
        except AssertionError:
            return False

    def is_building_adress_successful(self):
        try:
            expect(self.payment_header).to_be_visible()
            return True
        except AssertionError:
            return False



        
    




    



    


    
