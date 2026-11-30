"""Shared fixtures and hooks.

pytest-playwright already gives every test a brand new browser context and page,
so cookies / localStorage never leak between tests. That is what keeps the tests
independent and able to run in any order.
"""
from datetime import datetime
from pathlib import Path

import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.config import DEFAULT_TIMEOUT, PASSWORD, USERS

SCREENSHOT_DIR = Path(__file__).parent / "screenshots"


@pytest.fixture
def login_page(page):
    page.set_default_timeout(DEFAULT_TIMEOUT)
    lp = LoginPage(page)
    lp.open()
    return lp


@pytest.fixture
def inventory(login_page, page):
    """Logs in as the standard user and returns the Products page object."""
    login_page.login(USERS["standard"], PASSWORD)
    inv = InventoryPage(page)
    inv.title.wait_for()
    return inv


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Takes a full-page screenshot automatically when a test fails and
    attaches it to the pytest-html report."""
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or not report.failed:
        return
    page = item.funcargs.get("page")
    if page is None:  # API tests have no browser page
        return
    SCREENSHOT_DIR.mkdir(exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_path = SCREENSHOT_DIR / f"{item.name}_{stamp}.png"
    try:
        page.screenshot(path=str(file_path), full_page=True)
    except Exception as exc:  # browser may already be closed
        print(f"Could not take screenshot: {exc}")
        return
    html_plugin = item.config.pluginmanager.getplugin("html")
    if html_plugin:
        extras = getattr(report, "extras", [])
        extras.append(html_plugin.extras.image(str(file_path)))
        report.extras = extras
