import importlib.util as _ilu, os, pathlib
# Load the sibling under test by file path: task.py by default, or solution.py
# when USE_SOLUTION=1. Path-based loading sidesteps module-name clashes between
# the many identically named task.py/solution.py files across the tree.
_here = pathlib.Path(__file__).resolve().parent
_name = "solution" if os.getenv("USE_SOLUTION") else "task"
_spec = _ilu.spec_from_file_location(f"{_here.name}__{_name}", _here / f"{_name}.py")
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)


def test_compose():
    inc = lambda x: x + 1
    double = lambda x: x * 2
    assert _mod.compose(inc, double)(3) == 7

def test_repeat():
    inc = lambda x: x + 1
    assert _mod.repeat(inc, 3)(0) == 3

def test_repeat_zero_is_identity():
    inc = lambda x: x + 1
    assert _mod.repeat(inc, 0)(5) == 5
