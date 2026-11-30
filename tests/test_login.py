import pytest
from playwright.sync_api import expect

from pages.inventory_page import InventoryPage
from utils.config import PASSWORD, USERS
from utils.data_loader import load_json

NEGATIVE_CASES = load_json("login_negative.json")


@pytest.mark.login
def test_valid_login_shows_products_page(login_page, page):
    """Scenario 1"""
    login_page.login(USERS["standard"], PASSWORD)
    inventory = InventoryPage(page)
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(inventory.title).to_have_text("Products")
    expect(inventory.items).to_have_count(6)


@pytest.mark.login
@pytest.mark.parametrize("data", NEGATIVE_CASES, ids=[c["case"] for c in NEGATIVE_CASES])
def test_invalid_login_shows_error(login_page, page, data):
    """Scenarios 2, 3 and 4 - data-driven from data/login_negative.json"""
    login_page.login(data["username"], data["password"])
    expect(login_page.error).to_have_text(data["error"])
    # user must stay on the login page
    expect(page).to_have_url("https://www.saucedemo.com/")
    expect(login_page.login_button).to_be_visible()
