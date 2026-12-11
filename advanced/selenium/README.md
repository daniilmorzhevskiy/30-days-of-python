# advanced/selenium

The classic browser-automation library (predates Playwright, still everywhere in
QA and legacy stacks). Same local page, same assertions as the Playwright folder
— so you can compare the two APIs side by side.

Skipped by default; opt in with `RUN_E2E=1`:

```bash
pip install -r requirements.txt
RUN_E2E=1 pytest advanced/selenium -v
```

Selenium 4 uses **Selenium Manager** to fetch a matching driver automatically.
In a locked-down environment it will try to use a Chrome/Chromium binary on
PATH; set `CHROME_BIN=/opt/pw-browsers/chromium` if needed. If no driver/browser
is reachable the test skips with a clear message rather than failing.

### Exercises
1. Rewrite `test_click_updates_greeting` using explicit waits
   (`WebDriverWait` + `expected_conditions`).
2. Compare the locator API with Playwright's — which reads cleaner to you?

### Reference
- Selenium Python docs — https://www.selenium.dev/documentation/webdriver/
- Waits — https://www.selenium.dev/documentation/webdriver/waits/
- Selenium Manager — https://www.selenium.dev/documentation/selenium_manager/
