import pytest
from playwright.sync_api import expect

from pages.login_page import LoginPage


@pytest.mark.login
def test_logout_and_back_button_does_not_restore_session(inventory, page):
    """Scenario 10"""
    inventory.logout()
    login = LoginPage(page)
    expect(page).to_have_url("https://www.saucedemo.com/")
    expect(login.login_button).to_be_visible()

    page.go_back()
    # going back must not show the products page again
    expect(login.login_button).to_be_visible()
    expect(inventory.items).to_have_count(0)
