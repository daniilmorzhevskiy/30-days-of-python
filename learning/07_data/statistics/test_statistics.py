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

def test_summary_basic():
    out = _mod.summary([1, 2, 3, 4])
    assert out["mean"] == 2.5
    assert out["median"] == 2.5
    assert out["pstdev"] == pytest.approx(1.1180, abs=1e-4)

def test_summary_single():
    assert _mod.summary([5]) == {"mean": 5, "median": 5, "pstdev": 0}
