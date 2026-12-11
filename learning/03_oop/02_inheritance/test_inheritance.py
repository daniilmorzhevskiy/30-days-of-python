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

def test_rectangle():
    assert _mod.Rectangle(2, 3).area() == 6

def test_circle():
    assert round(_mod.Circle(1).area(), 2) == 3.14

def test_polymorphism():
    shapes = [_mod.Rectangle(2, 2), _mod.Circle(1)]
    total = sum(s.area() for s in shapes)
    assert round(total, 2) == 7.14

def test_base_is_abstract():
    with pytest.raises(NotImplementedError):
        _mod.Shape().area()
