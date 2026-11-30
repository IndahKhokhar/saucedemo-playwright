import pytest
from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.data_loader import load_csv

MISSING_FIELD_CASES = load_csv("checkout_missing_fields.csv")
BASE = "https://www.saucedemo.com"


def go_to_checkout(inventory, page, slugs):
    for slug in slugs:
        inventory.add_to_cart(slug)
    inventory.open_cart()
    CartPage(page).start_checkout()
    return CheckoutPage(page)


@pytest.mark.checkout
def test_checkout_end_to_end(inventory, page):
    """Scenario 8"""
    checkout = go_to_checkout(inventory, page, ["sauce-labs-backpack", "sauce-labs-onesie"])
    checkout.fill_information("Ali", "Khan", "54000")
    expect(page).to_have_url(f"{BASE}/checkout-step-two.html")
    checkout.finish()
    expect(page).to_have_url(f"{BASE}/checkout-complete.html")
    expect(checkout.complete_header).to_have_text("Thank you for your order!")
    # cart should be empty once the order is placed
    expect(checkout.cart_badge).to_have_count(0)


@pytest.mark.checkout
@pytest.mark.parametrize("row", MISSING_FIELD_CASES, ids=[r["case"] for r in MISSING_FIELD_CASES])
def test_checkout_missing_information(inventory, page, row):
    """Scenario 9 - data-driven from data/checkout_missing_fields.csv"""
    checkout = go_to_checkout(inventory, page, ["sauce-labs-backpack"])
    checkout.fill_information(row["first_name"], row["last_name"], row["postal_code"])
    expect(checkout.error).to_have_text(row["error"])
    expect(page).to_have_url(f"{BASE}/checkout-step-one.html")


@pytest.mark.checkout
def test_overview_totals_are_correct(inventory, page):
    """Scenario 12 - item total = sum of prices, total = item total + tax"""
    checkout = go_to_checkout(
        inventory, page, ["sauce-labs-backpack", "sauce-labs-bike-light", "sauce-labs-fleece-jacket"]
    )
    checkout.fill_information("Ali", "Khan", "54000")
    expect(checkout.total).to_be_visible()
    prices, item_total, tax, total = checkout.summary_values()
    assert len(prices) == 3
    assert round(sum(prices), 2) == item_total, f"{prices} do not add up to {item_total}"
    assert round(item_total + tax, 2) == total, f"{item_total} + {tax} != {total}"
    # SauceDemo charges 8% tax; allow one cent for rounding
    assert abs(tax - round(item_total * 0.08, 2)) <= 0.01
