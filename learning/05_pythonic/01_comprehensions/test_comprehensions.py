import importlib.util as _ilu, os, pathlib
# Load the sibling under test by file path: task.py by default, or solution.py
# when USE_SOLUTION=1. Path-based loading sidesteps module-name clashes between
# the many identically named task.py/solution.py files across the tree.
_here = pathlib.Path(__file__).resolve().parent
_name = "solution" if os.getenv("USE_SOLUTION") else "task"
_spec = _ilu.spec_from_file_location(f"{_here.name}__{_name}", _here / f"{_name}.py")
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)


def test_squares():
    assert _mod.squares_of_evens([1, 2, 3, 4]) == [4, 16]

def test_squares_empty():
    assert _mod.squares_of_evens([1, 3, 5]) == []

def test_invert():
    assert _mod.invert({"a": 1, "b": 2}) == {1: "a", 2: "b"}
