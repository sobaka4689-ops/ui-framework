from playwright.sync_api import expect


class CartPage:
    def __init__(self, page):
        self.page = page
        self.cart = self.page.locator("[data-test=\"nav-cart\"]")
        self.product_names = self.page.locator('[data-test="product-title"]')
        self.product_prices = self.page.locator('[data-test="product-price"]')
        self.product_quantity = self.page.locator("[data-test=\"product-quantity\"]")
        self.products_price_total = self.page.locator('[data-test="line-price"]')
        self.cart_total = self.page.locator("[data-test=\"cart-total\"]")
        self.remove_buttons = self.page.locator(".btn-danger")
        self.checkout_button = self.page.locator("[data-test=\"proceed-1\"]")
        self.toast_container = self.page.locator(".toast-container")
        self.quantity = self.page.locator("[data-test=\"product-quantity\"]")

    def open(self):
        self.cart.click()
        expect(self.product_names.first).to_be_visible()

    def get_products(self):
        products = []

        for i in range(self.product_names.count()):
            name = self.product_names.nth(i).text_content().strip()

            quantity = self.product_quantity.nth(i).input_value()
            quantity = float(quantity)

            price = self.product_prices.nth(i).text_content()
            price = float(price.replace("$", ""))

            total = self.products_price_total.nth(i).text_content().strip()
            total = float(total.replace("$", ""))

            products.append({
                "name": name,
                "price": price,
                "quantity": quantity,
                "total": total
            })

        return products

    def get_cart_total(self):
        expect(self.toast_container.first).not_to_be_visible()

        self.page.wait_for_load_state("networkidle")
        cart_total = self.cart_total.text_content().strip()
        cart_total = float(cart_total.replace("$", ""))


        return cart_total

    def is_empty(self):
        try:
            expect(self.product_names.first).not_to_be_visible()
            return True
        except AssertionError:
            return False


    def remove_product_by_name(self, name):
        for i in range(self.product_names.count()):
            product_name = self.product_names.nth(i).text_content().strip()
            remove_button = self.remove_buttons.nth(i)

            if product_name == name:
                remove_button.click()
                expect(self.toast_container.first).to_be_visible()
                self.page.wait_for_load_state("networkidle")
                return True

        return False

    def remove_all_products(self):
        while True:
            count = self.remove_buttons.count()
            if count == 0:
                break

            self.remove_buttons.first.click()
            expect(self.remove_buttons).to_have_count(count - 1)

    def change_quantity(self, name, value):
        for i in range(self.product_names.count()):
            product_name = self.product_names.nth(i).text_content().strip()

            if product_name == name:
                self.product_quantity.nth(i).fill(value)
                self.page.mouse.click(10, 10)

                expect(self.toast_container.first).to_be_visible()
                return

        raise ValueError(f"Product '{name}' not found")

    def procced_to_checkout(self):
        expect(self.checkout_button).to_be_visible()
        self.checkout_button.click()

    def get_quantity(self, name):
        expect(self.product_names.first).to_be_visible()

        for i in range(self.product_names.count()):
            if self.product_names.nth(i).text_content().strip() == name:
                return float(self.quantity.nth(i).input_value())

        return None


    

    


