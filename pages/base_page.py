"""Shared behaviour for every page object."""
from playwright.sync_api import Page


class BasePage:
    def __init__(self, page: Page):
        self.page = page
        # Header elements exist on every logged-in page, so they live here
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.cart_link = page.locator(".shopping_cart_link")
        self.menu_button = page.locator("#react-burger-menu-btn")
        self.logout_link = page.locator("#logout_sidebar_link")
        self.title = page.locator(".title")

    def open_cart(self):
        self.cart_link.click()

    def logout(self):
        self.menu_button.click()
        # Playwright waits for the slide-in menu link to become visible and stable
        self.logout_link.click()
