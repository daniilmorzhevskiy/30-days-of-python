import importlib.util as _ilu, os, pathlib
# Load the sibling under test by file path: task.py by default, or solution.py
# when USE_SOLUTION=1. Path-based loading sidesteps module-name clashes between
# the many identically named task.py/solution.py files across the tree.
_here = pathlib.Path(__file__).resolve().parent
_name = "solution" if os.getenv("USE_SOLUTION") else "task"
_spec = _ilu.spec_from_file_location(f"{_here.name}__{_name}", _here / f"{_name}.py")
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)


from datetime import date

def test_days():
    assert _mod.days_between(date(2020, 1, 1), date(2020, 1, 31)) == 30

def test_days_absolute():
    assert _mod.days_between(date(2020, 1, 31), date(2020, 1, 1)) == 30

def test_reformat():
    assert _mod.reformat("2020-01-31") == "31/01/2020"
