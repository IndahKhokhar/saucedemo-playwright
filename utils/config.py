"""Central place for test settings so nothing is hard-coded inside tests."""
import os

# SauceDemo publishes these demo accounts on its own login page.
# They can be overridden with environment variables if the site ever changes them.
PASSWORD = os.getenv("SAUCE_PASSWORD", "secret_sauce")

USERS = {
    "standard": os.getenv("SAUCE_STANDARD_USER", "standard_user"),
    "locked": os.getenv("SAUCE_LOCKED_USER", "locked_out_user"),
}

# Default timeout (ms) for Playwright waits and expect() assertions.
DEFAULT_TIMEOUT = int(os.getenv("PW_TIMEOUT", "10000"))
