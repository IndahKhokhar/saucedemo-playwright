# SauceDemo UI Automation – Playwright + pytest

SQE deficiency assignment, Part A. Automates login, inventory, cart and checkout
scenarios on https://www.saucedemo.com using the Page Object Model.

## Requirements
- Python 3.10 or newer
- Internet access (tests run against the live demo site)

## Setup
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m playwright install chromium firefox
```

## Running
```bash
pytest                              # full suite, Chromium, headless
pytest --headed --slowmo 300        # watch it run
pytest --browser firefox            # another browser
pytest tests/test_hello.py           # setup check only
pytest -m checkout                  # only one group (login, inventory, cart, checkout, api)

```
The HTML report is written to `reports/report.html`.
Screenshots of failed tests are saved to `screenshots/` and embedded in the report.

## Structure
| Folder / file | Purpose |
|---|---|
| `pages/` | Page objects – locators and actions for each screen |
| `tests/` | Test files – only test steps and assertions |
| `data/` | External test data (JSON / CSV) for data-driven tests |
| `utils/` | Config and data-loading helpers |
| `conftest.py` | Fixtures (login, timeouts) and the screenshot-on-failure hook |
| `pytest.ini` | Base URL, markers and report options |
| `.github/workflows/` | GitHub Actions pipeline (Chromium + Firefox) |

## Running online (GitHub Actions)
Every push runs the suite on Chromium and Firefox. On the Actions tab you can also press
**Run workflow**. Each run shows a results table in its summary and uploads `results-<browser>`
containing the HTML report, a screenshot of every test (`test-results/`) and failure screenshots.

## Notes
- No `time.sleep()` anywhere; all waiting is done by Playwright auto-wait and `expect()`.
- Every test gets a fresh browser context, so tests can run in any order.
- Demo credentials are the public ones shown on the SauceDemo login page; they can be overridden
  with the `SAUCE_PASSWORD`, `SAUCE_STANDARD_USER` and `SAUCE_LOCKED_USER` environment variables.
