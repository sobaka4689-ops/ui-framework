from playwright.sync_api import expect


class ProductPage:
    def __init__(self, page):
        self.page = page
        self.product_name = self.page.locator("[data-test=\"product-name\"]")
        self.product_price = self.page.locator("[data-test=\"unit-price\"]")
        self.description = self.page.locator('[data-test="product-description"]')
        self.add_to_cart_button = self.page.locator('[data-test="add-to-cart"]')
        self.out_of_stock = self.page.locator('[data-test="out-of-stock"]')
        self.quantity = self.page.locator('[data-test="quantity"]')
        self.increase_quantity_button = self.page.locator("[data-test=\"increase-quantity\"]")
        self.decrease_quantity_button = self.page.locator("[data-test=\"decrease-quantity\"]")
        self.successful_conteiner = self.page.locator(".toast-container")

    def get_name(self):
        expect(self.product_name).to_be_visible()
        return self.product_name.text_content().strip()

    def get_price(self):
        expect(self.product_price).to_be_visible()

        price = self.product_price.text_content().strip()
        price = float(price)

        return price

    def get_description(self):
        expect(self.description).to_be_visible()
        return self.description.text_content().strip()

    def add_to_cart(self):
        expect(self.add_to_cart_button).to_be_visible()

        self.add_to_cart_button.click()

        expect(self.successful_conteiner).to_be_visible()

    def is_out_of_stock(self):
        expect(self.product_name).to_be_visible()

        if self.out_of_stock.is_visible():
            return True

        return False

    def get_quantity(self):
        expect(self.product_name).to_be_visible()
        return int(self.quantity.input_value())

    def increase_quantity(self):
        expect(self.product_name).to_be_visible()
        self.increase_quantity_button.click()

    def decrease_quantity(self):
        expect(self.product_name).to_be_visible()
        self.decrease_quantity_button.click()


