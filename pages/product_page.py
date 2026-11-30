from playwright.sync_api import Page
from pages.base_page import BasePage


class ProductPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.name = page.locator(".inventory_details_name")
        self.price = page.locator(".inventory_details_price")
        self.back_button = page.locator("[data-test='back-to-products']")
