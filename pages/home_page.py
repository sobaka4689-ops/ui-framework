from playwright.sync_api import expect
import random


class HomePage:
    def __init__(self, page):
        self.page = page
        self.homepage_button = self.page.locator("[data-test=\"nav-home\"]")
        self.products = self.page.locator(".card")
        self.products_names = self.page.locator('[data-test="product-name"]')
        self.products_prices = self.page.locator('[data-test="product-price"]')
        self.nav_menu = self.page.locator("[data-test=\"nav-menu\"]")
        self.signnout_button = self.page.locator("[data-test=\"nav-sign-out\"]")
        self.search_query = self.page.locator("[data-test=\"search-query\"]")
        self.search_button = self.page.locator("[data-test=\"search-submit\"]")
        self.category_labels = self.page.locator("label")
        self.search_caption = self.page.locator('[data-test="search-caption"]')
        self.search_result_count = self.page.get_by_test_id("search-result-count")
        self.out_of_stock = self.page.locator('[data-test="out-of-stock"]')
        self.cart_title = self.page.locator(".card-title")
        self.cart_quantity = self.page.locator('[data-test="cart-quantity"]')

    def open(self):
        self.homepage_button.click()
        expect(self.products.first).to_be_visible()

    def is_logged_in(self):
        return self.nav_menu.is_visible()

    def logout(self):
        self.nav_menu.click()
        self.signnout_button.click()

    def search_product(self, name):
        self.search_query.fill(name)
        self.search_button.click()

        expect(self.search_result_count).to_be_visible()

        self.page.wait_for_load_state("networkidle")

        try:
            expect(self.products.first).to_be_visible()
            return True
        except AssertionError:
            return False

    def open_product(self, name):
        expect(self.products.first).to_be_visible()

        for i in range(self.products.count()):
            product = self.products.nth(i)
            product_name = product.locator('[data-test="product-name"]').text_content().strip()

            if product_name == name:
                product.click()
                return True

        return False

    def get_products_count(self):
        count = 0

        for i in range(self.products.count()):
            if self.products.nth(i).is_visible():
                count += 1

        return count

    def get_product_names(self):
        expect(self.products_names.first).to_be_visible()

        names = []

        for i in range(self.products_names.count()):
            product = self.products_names.nth(i)

            if product.is_visible():
                names.append(product.text_content().strip())

        return names

    def open_random_product(self):
        random_index = random.randint(0, self.products.count() - 1)

        name = self.products_names.nth(random_index).text_content().strip()

        price = self.products_prices.nth(random_index).text_content().strip()
        price = float(price.replace("$", ""))

        self.products.nth(random_index).click()

        return {
            "name": name,
            "price": price
        }

    def select_category(self, name):
        expect(self.category_labels.first).to_be_visible()

        self.page.wait_for_load_state("networkidle")

        for i in range(self.category_labels.count()):
            label = self.category_labels.nth(i)

            if label.text_content().strip() == name:
                label.click()
                return True

        return False

    def is_searched(self):
        expect(self.search_caption).to_be_visible()

    def get_cart_quantity(self):
        return int(self.cart_quantity.text_content().strip())

                









