import importlib.util as _ilu, os, pathlib
# Load the sibling under test by file path: task.py by default, or solution.py
# when USE_SOLUTION=1. Path-based loading sidesteps module-name clashes between
# the many identically named task.py/solution.py files across the tree.
_here = pathlib.Path(__file__).resolve().parent
_name = "solution" if os.getenv("USE_SOLUTION") else "task"
_spec = _ilu.spec_from_file_location(f"{_here.name}__{_name}", _here / f"{_name}.py")
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)


def test_add():
    assert _mod.Vector2D(1, 2) + _mod.Vector2D(3, 4) == _mod.Vector2D(4, 6)

def test_repr():
    assert repr(_mod.Vector2D(1, 2)) == "Vector2D(1, 2)"

def test_abs():
    assert abs(_mod.Vector2D(3, 4)) == 5.0

def test_eq_type_mismatch():
    assert (_mod.Vector2D(1, 2) == (1, 2)) is False
