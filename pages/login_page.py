from playwright.sync_api import expect


class LoginPage:
    def __init__(self, page):
        self.page = page
        self.sign_in_button = self.page.locator('[data-test="nav-sign-in"]')
        self.login_title = self.page.get_by_text("Login Sign in with Google or")
        self.email_input = self.page.locator('[data-test="email"]')
        self.password_input = self.page.locator('[data-test="password"]')
        self.login_button = self.page.locator('[data-test="login-submit"]')
        self.error_message = self.page.locator(".alert.alert-danger").first

    def open(self):
        self.sign_in_button.click()
        expect(self.login_title).to_be_visible()

    def login(self, email, password):
        self.email_input.fill(email)
        self.password_input.fill(password)
        self.login_button.click()

    def is_logged_in(self):
        try:
            expect(self.page).to_have_url("https://practicesoftwaretesting.com/account")
            return True
        except AssertionError:
            return False

    def get_error_message(self):
        try:
            expect(self.error_message).to_be_visible()
            return self.error_message.text_content().strip()
        except AssertionError:
            return None

    def is_login_button_visible(self):
        return self.login_button.is_visible()

