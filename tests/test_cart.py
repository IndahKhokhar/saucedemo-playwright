import pytest
from playwright.sync_api import expect

from pages.cart_page import CartPage
from utils.data_loader import load_json

PRODUCTS = load_json("products.json")


@pytest.mark.cart
@pytest.mark.parametrize("set_name", ["single_item", "multiple_items"])
def test_add_items_badge_and_cart_match(inventory, page, set_name):
    """Scenario 6"""
    items = PRODUCTS[set_name]
    for item in items:
        inventory.add_to_cart(item["slug"])
    expect(inventory.cart_badge).to_have_text(str(len(items)))

    inventory.open_cart()
    cart = CartPage(page)
    expect(cart.cart_items).to_have_count(len(items))
    expect(cart.item_names).to_have_text([i["name"] for i in items])


@pytest.mark.cart
def test_remove_item_updates_badge(inventory, page):
    """Scenario 7"""
    for item in PRODUCTS["multiple_items"]:
        inventory.add_to_cart(item["slug"])
    inventory.open_cart()
    cart = CartPage(page)
    cart.remove("sauce-labs-bike-light")
    expect(cart.cart_items).to_have_count(2)
    expect(cart.cart_badge).to_have_text("2")
    expect(cart.item_names.filter(has_text="Bike Light")).to_have_count(0)


@pytest.mark.cart
def test_removing_last_item_hides_badge(inventory):
    """Scenario 7 (edge case) - badge should disappear, not show 0"""
    inventory.add_to_cart("sauce-labs-backpack")
    expect(inventory.cart_badge).to_have_text("1")
    inventory.remove_from_list("sauce-labs-backpack")
    expect(inventory.cart_badge).to_have_count(0)
