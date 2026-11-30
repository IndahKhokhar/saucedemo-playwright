from playwright.sync_api import Page
from pages.base_page import BasePage


class InventoryPage(BasePage):
    SORT_OPTIONS = {"name_az": "az", "name_za": "za", "price_low_high": "lohi", "price_high_low": "hilo"}

    def __init__(self, page: Page):
        super().__init__(page)
        self.sort_dropdown = page.locator("[data-test='product-sort-container']")
        self.item_names = page.locator(".inventory_item_name")
        self.item_prices = page.locator(".inventory_item_price")
        self.items = page.locator(".inventory_item")

    def sort_by(self, option_key):
        self.sort_dropdown.select_option(self.SORT_OPTIONS[option_key])

    def names(self):
        return self.item_names.all_inner_texts()

    def prices(self):
        return [float(p.replace("$", "")) for p in self.item_prices.all_inner_texts()]

    def add_to_cart(self, product_slug):
        # e.g. 'sauce-labs-backpack' -> [data-test='add-to-cart-sauce-labs-backpack']
        self.page.locator(f"[data-test='add-to-cart-{product_slug}']").click()

    def remove_from_list(self, product_slug):
        self.page.locator(f"[data-test='remove-{product_slug}']").click()

    def price_of(self, product_name):
        item = self.items.filter(has_text=product_name)
        return item.locator(".inventory_item_price").inner_text()

    def open_product(self, product_name):
        self.item_names.filter(has_text=product_name).click()
