import re

import pytest
from playwright.sync_api import expect

from pages.product_page import ProductPage


@pytest.mark.inventory
@pytest.mark.parametrize("option", ["name_az", "name_za"])
def test_sort_by_name(inventory, option):
    """Scenario 5 (names)"""
    inventory.sort_by(option)
    names = inventory.names()
    assert len(names) == 6
    assert names == sorted(names, reverse=(option == "name_za")), f"Wrong order: {names}"


@pytest.mark.inventory
@pytest.mark.parametrize("option", ["price_low_high", "price_high_low"])
def test_sort_by_price(inventory, option):
    """Scenario 5 (prices)"""
    inventory.sort_by(option)
    prices = inventory.prices()
    assert len(prices) == 6
    assert prices == sorted(prices, reverse=(option == "price_high_low")), f"Wrong order: {prices}"


@pytest.mark.inventory
def test_product_detail_matches_inventory(inventory, page):
    """Scenario 11"""
    product = "Sauce Labs Fleece Jacket"
    list_price = inventory.price_of(product)
    inventory.open_product(product)
    detail = ProductPage(page)
    expect(page).to_have_url(re.compile(r"inventory-item\.html\?id=\d+"))
    expect(detail.name).to_have_text(product)
    expect(detail.price).to_have_text(list_price)
