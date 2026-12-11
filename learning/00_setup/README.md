> 📖 **Теория модуля:** [./THEORY.md](./THEORY.md) — прочти перед решением задач.

# 00 · Setup & tooling

Goal: get a working interpreter, a virtual environment, and `pytest` running.

## 1. Virtual environment
```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
python -V
```

## 2. Install dependencies
```bash
pip install -r requirements.txt
```

## 3. Run the sanity test
```bash
pytest learning/00_setup/test_setup.py
```
It should pass immediately — if it does, your toolchain works.

### Reference
- venv — https://docs.python.org/3/library/venv.html
- pip — https://pip.pypa.io/en/stable/getting-started/
- pytest — https://docs.pytest.org/en/stable/getting-started.html
