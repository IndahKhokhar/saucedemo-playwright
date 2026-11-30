"""Bonus: a few API checks in the same suite, using Playwright's request context.
System under test: JSONPlaceholder (fake REST API)."""
import pytest

API_URL = "https://jsonplaceholder.typicode.com"


@pytest.fixture(scope="module")
def api(playwright):
    ctx = playwright.request.new_context(base_url=API_URL)
    yield ctx
    ctx.dispose()


@pytest.mark.api
def test_get_post_returns_expected_body(api):
    resp = api.get("/posts/1")
    assert resp.status == 200
    assert "application/json" in resp.headers["content-type"]
    body = resp.json()
    assert body["id"] == 1 and body["userId"] == 1


@pytest.mark.api
def test_create_post(api):
    payload = {"title": "sqe", "body": "deficiency project", "userId": 7}
    resp = api.post("/posts", data=payload)
    assert resp.status == 201
    assert resp.json()["title"] == "sqe"


@pytest.mark.api
def test_unknown_post_returns_404(api):
    resp = api.get("/posts/99999")
    assert resp.status == 404
