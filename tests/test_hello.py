"""Setup check (Task 3): proves Python, pytest and Playwright are installed correctly."""
from playwright.sync_api import expect


def test_hello_world(page):
    page.goto("https://www.saucedemo.com")
    expect(page).to_have_title("Swag Labs")
