# advanced/playwright

Browser automation / end-to-end testing with Playwright.

These tests drive a real headless Chromium against a local HTML page
(`page.html`), served over HTTP by a pytest fixture. They are **heavy** and are
skipped by default — opt in with `RUN_E2E=1`:

```bash
pip install -r requirements.txt       # installs the playwright python package
RUN_E2E=1 pytest advanced/playwright -v
```

This environment ships a pre-installed Chromium at `/opt/pw-browsers/chromium`,
so you do NOT need to run `playwright install`. The test points Playwright at it
via `executable_path`.

### Exercises
1. Add a test that fills the `#name` input and asserts the greeting updates.
2. Capture a screenshot on failure (hint: `page.screenshot(path=...)`).

### Reference
- Playwright for Python — https://playwright.dev/python/docs/intro
- Assertions — https://playwright.dev/python/docs/test-assertions
- Selectors / locators — https://playwright.dev/python/docs/locators
