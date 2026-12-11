import importlib.util as _ilu, os, pathlib
# Load the sibling under test by file path: task.py by default, or solution.py
# when USE_SOLUTION=1. Path-based loading sidesteps module-name clashes between
# the many identically named task.py/solution.py files across the tree.
_here = pathlib.Path(__file__).resolve().parent
_name = "solution" if os.getenv("USE_SOLUTION") else "task"
_spec = _ilu.spec_from_file_location(f"{_here.name}__{_name}", _here / f"{_name}.py")
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)


import pytest

def test_transfer():
    bank = _mod.Bank()
    a = bank.open_account("Ann", 100)
    b = bank.open_account("Bob", 0)
    bank.transfer(a, b, 40)
    assert bank.balance(a) == 60
    assert bank.balance(b) == 40

def test_overdraft_is_atomic():
    bank = _mod.Bank()
    a = bank.open_account("Ann", 10)
    b = bank.open_account("Bob", 0)
    with pytest.raises(ValueError):
        bank.transfer(a, b, 999)
    assert bank.balance(a) == 10    # unchanged
    assert bank.balance(b) == 0     # deposit never happened

def test_unknown_account():
    bank = _mod.Bank()
    with pytest.raises(KeyError):
        bank.balance("nope")
