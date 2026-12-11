import os
import pytest

pytest.importorskip("playwright")
if not os.getenv("RUN_E2E"):
    pytest.skip("browser E2E is opt-in; set RUN_E2E=1", allow_module_level=True)

from playwright.sync_api import sync_playwright

import contextlib, functools, http.server, pathlib, threading
import pytest

HERE = pathlib.Path(__file__).resolve().parent


@pytest.fixture
def base_url():
    """Serve this folder over HTTP on an ephemeral port for the test's lifetime."""
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(HERE))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    port = server.server_address[1]
    try:
        yield f"http://127.0.0.1:{port}"
    finally:
        server.shutdown()


CHROMIUM = "/opt/pw-browsers/chromium"


@pytest.fixture
def page(base_url):
    with sync_playwright() as p:
        kwargs = {"headless": True, "args": ["--no-sandbox"]}
        if os.path.exists(CHROMIUM):
            kwargs["executable_path"] = CHROMIUM
        browser = p.chromium.launch(**kwargs)
        pg = browser.new_page()
        pg.goto(base_url + "/page.html")
        yield pg
        browser.close()


def test_title_text(page):
    assert page.inner_text("#title") == "Hello, world"


def test_click_updates_greeting(page):
    page.fill("#name", "Ada")
    page.click("#greet")
    assert page.inner_text("#greeting") == "Hello, Ada"
