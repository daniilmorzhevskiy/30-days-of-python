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

def test_equality():
    assert _mod.Point(0, 0) == _mod.Point(0, 0)

def test_distance():
    assert _mod.Point(0, 0).distance_to(_mod.Point(3, 4)) == 5.0

def test_frozen_hashable():
    assert hash(_mod.Point(1, 2)) == hash(_mod.Point(1, 2))

def test_immutable():
    p = _mod.Point(1, 2)
    with pytest.raises(Exception):
        p.x = 9
