# advanced/pytest

The testing toolkit a Strong Junior is expected to wield. This folder is a
**worked, passing example** — read the code, run it, then tweak it.

```bash
pip install -r requirements.txt
pytest advanced/pytest -v
```

`test_shopping_cart.py` demonstrates, with comments, the features you will use
daily:

| Feature | What it's for |
|---------|---------------|
| plain `assert` | pytest rewrites asserts to show rich diffs |
| **fixtures** | reusable setup/teardown (`@pytest.fixture`) |
| `tmp_path` | throwaway filesystem per test (built-in fixture) |
| **parametrize** | one test body, many input/expected pairs |
| `pytest.raises` | assert an exception is raised |
| **monkeypatch** | replace functions/attrs/env for a test |
| **markers** | tag & select tests (`-m`), e.g. `slow` |

Run only fast tests: `pytest advanced/pytest -m "not slow"`.

### Exercises
1. Add a `@pytest.fixture` that returns a cart pre-loaded with 3 items.
2. Parametrize `test_total` with 3 more cases.
3. Add a `remove(name)` method to `Cart` and a test that `pytest.raises(KeyError)`
   for an unknown item.

### Reference
- Getting started — https://docs.pytest.org/en/stable/getting-started.html
- Fixtures — https://docs.pytest.org/en/stable/how-to/fixtures.html
- Parametrize — https://docs.pytest.org/en/stable/how-to/parametrize.html
- monkeypatch — https://docs.pytest.org/en/stable/how-to/monkeypatch.html
- Markers — https://docs.pytest.org/en/stable/how-to/mark.html
