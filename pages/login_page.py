from playwright.sync_api import Page
from pages.base_page import BasePage


class LoginPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        # data-test attributes are added by the developers for testing, so they are
        # the most stable locators on this site
        self.username = page.locator("[data-test='username']")
        self.password = page.locator("[data-test='password']")
        self.login_button = page.locator("[data-test='login-button']")
        self.error = page.locator("[data-test='error']")

    def open(self):
        self.page.goto("/")  # base_url comes from pytest.ini

    def login(self, username, password):
        self.username.fill(username)
        self.password.fill(password)
        self.login_button.click()
