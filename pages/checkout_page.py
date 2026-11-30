from playwright.sync_api import Page
from pages.base_page import BasePage
from utils.data_loader import money


class CheckoutPage(BasePage):
    """Covers all three checkout screens: information, overview and complete."""

    def __init__(self, page: Page):
        super().__init__(page)
        # step one - your information
        self.first_name = page.locator("[data-test='firstName']")
        self.last_name = page.locator("[data-test='lastName']")
        self.postal_code = page.locator("[data-test='postalCode']")
        self.continue_button = page.locator("[data-test='continue']")
        self.error = page.locator("[data-test='error']")
        # step two - overview
        self.overview_prices = page.locator(".cart_item .inventory_item_price")
        self.subtotal = page.locator(".summary_subtotal_label")
        self.tax = page.locator(".summary_tax_label")
        self.total = page.locator(".summary_total_label")
        self.finish_button = page.locator("[data-test='finish']")
        # complete
        self.complete_header = page.locator(".complete-header")

    def fill_information(self, first, last, postal):
        self.first_name.fill(first)
        self.last_name.fill(last)
        self.postal_code.fill(postal)
        self.continue_button.click()

    def summary_values(self):
        """Returns (item prices list, item total, tax, total) as floats."""
        prices = [money(p) for p in self.overview_prices.all_inner_texts()]
        return prices, money(self.subtotal.inner_text()), money(self.tax.inner_text()), money(self.total.inner_text())

    def finish(self):
        self.finish_button.click()
