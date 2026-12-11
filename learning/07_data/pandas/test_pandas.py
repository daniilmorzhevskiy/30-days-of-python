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
pytest.importorskip("pandas")

RECORDS = [
    {"team": "a", "pts": 10},
    {"team": "a", "pts": 20},
    {"team": "b", "pts": 5},
]

def test_average_by():
    out = _mod.average_by(RECORDS, "team", "pts")
    assert out == {"a": 15.0, "b": 5.0}
