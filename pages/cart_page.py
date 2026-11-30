from playwright.sync_api import Page
from pages.base_page import BasePage


class CartPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.cart_items = page.locator(".cart_item")
        self.item_names = page.locator(".cart_item .inventory_item_name")
        self.checkout_button = page.locator("[data-test='checkout']")

    def remove(self, product_slug):
        self.page.locator(f"[data-test='remove-{product_slug}']").click()

    def start_checkout(self):
        self.checkout_button.click()
