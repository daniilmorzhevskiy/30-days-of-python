import importlib.util as _ilu, os, pathlib
# Load the sibling under test by file path: task.py by default, or solution.py
# when USE_SOLUTION=1. Path-based loading sidesteps module-name clashes between
# the many identically named task.py/solution.py files across the tree.
_here = pathlib.Path(__file__).resolve().parent
_name = "solution" if os.getenv("USE_SOLUTION") else "task"
_spec = _ilu.spec_from_file_location(f"{_here.name}__{_name}", _here / f"{_name}.py")
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)


def test_hit():
    assert _mod.get_in({"a": {"b": 1}}, ["a", "b"]) == 1

def test_missing_key():
    assert _mod.get_in({"a": {"b": 1}}, ["a", "x"], 0) == 0

def test_list_index():
    assert _mod.get_in({"a": [10, 20]}, ["a", 1]) == 20

def test_none_input():
    assert _mod.get_in(None, ["a"], "miss") == "miss"
