# 🐍 30 Days of Python → Strong Junior track

![30DaysOfPython](./images/30DaysOfPython_banner3@2x.png)

A **test-driven path to Strong Junior Python Developer**. The original
day-by-day tutorials (by [Asabeneh Yetayeh](https://www.linkedin.com/in/asabeneh/))
have been folded into the learning modules as `THEORY.md` / reading material,
so each topic lives in one place: **theory + graded tasks together**.

## ▶ Start here → [LEARNING.md](./LEARNING.md)

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest                      # runs the whole tree
```

Each task folder holds: `README.md` (spec) · `THEORY.md` (concepts, where
present) · `task.py` (your stub) · `solution.py` (reference + links) ·
`test_<topic>.py`. Implement `task.py` until `pytest` goes green; peek at
`solution.py` if stuck.

## Structure

| Stage | Folder | Focus |
|-------|--------|-------|
| 0 | [`learning/00_setup`](./learning/00_setup) | intro, venv, pip, how to run things |
| 1 | [`learning/01_fundamentals`](./learning/01_fundamentals) | types, strings, collections, control flow |
| 2 | [`learning/02_functions_modules`](./learning/02_functions_modules) | functions, args, scope, higher-order, modules |
| 3 | [`learning/03_oop`](./learning/03_oop) | classes, inheritance, dunder, dataclasses |
| 4 | [`learning/04_errors_io`](./learning/04_errors_io) | exceptions, files, regex, datetime |
| 5 | [`learning/05_pythonic`](./learning/05_pythonic) | comprehensions, iterators/generators, decorators |
| 6 | [`learning/06_mini_projects`](./learning/06_mini_projects) | multi-file apps tying it together |
| 7 | [`learning/07_data`](./learning/07_data) | numpy, pandas, statistics (reading) |
| 8 | [`learning/08_web_data`](./learning/08_web_data) | web scraping, mongodb (reading) |
| A | [`advanced/pytest`](./advanced/pytest) | fixtures, parametrize, mocking, markers |
| A | [`advanced/api`](./advanced/api) | build your own API: Flask, then FastAPI |
| A | [`advanced/playwright`](./advanced/playwright) | browser automation / E2E |
| A | [`advanced/selenium`](./advanced/selenium) | browser automation (classic) |
| A | [`postman_js`](./postman_js) | JS test scripts for Postman (pm.test / pm.expect) |

> Original tutorial content is preserved inside the modules above. The old
> `NN_Day_*` folders were removed once their material was migrated; everything
> remains recoverable from git history.
