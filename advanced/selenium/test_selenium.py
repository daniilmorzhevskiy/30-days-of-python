import os
import pytest

pytest.importorskip("selenium")
if not os.getenv("RUN_E2E"):
    pytest.skip("browser E2E is opt-in; set RUN_E2E=1", allow_module_level=True)

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import WebDriverException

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


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    chrome_bin = os.getenv("CHROME_BIN") or "/opt/pw-browsers/chromium"
    if os.path.exists(chrome_bin):
        options.binary_location = chrome_bin
    try:
        drv = webdriver.Chrome(options=options)
    except WebDriverException as exc:
        pytest.skip(f"no usable Chrome driver/browser: {exc}")
    yield drv
    drv.quit()


def test_title_text(driver, base_url):
    driver.get(base_url + "/page.html")
    assert driver.find_element(By.ID, "title").text == "Hello, world"


def test_click_updates_greeting(driver, base_url):
    driver.get(base_url + "/page.html")
    driver.find_element(By.ID, "name").send_keys("Ada")
    driver.find_element(By.ID, "greet").click()
    assert driver.find_element(By.ID, "greeting").text == "Hello, Ada"
