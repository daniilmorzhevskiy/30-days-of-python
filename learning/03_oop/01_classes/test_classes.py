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

def test_deposit():
    acc = _mod.BankAccount("Ann", 100)
    acc.deposit(50)
    assert acc.balance == 150

def test_withdraw():
    acc = _mod.BankAccount("Ann", 100)
    acc.withdraw(30)
    assert acc.balance == 70

def test_overdraw_raises():
    acc = _mod.BankAccount("Ann", 100)
    with pytest.raises(ValueError):
        acc.withdraw(999)

def test_bad_amount_raises():
    acc = _mod.BankAccount("Ann", 100)
    with pytest.raises(ValueError):
        acc.deposit(-5)
