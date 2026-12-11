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

def test_add_returns_ids():
    t = _mod.TodoList()
    assert t.add("a") == 1
    assert t.add("b") == 2

def test_complete_moves_to_done():
    t = _mod.TodoList()
    a = t.add("buy milk")
    t.add("call mom")
    t.complete(a)
    assert t.pending() == ["call mom"]
    assert t.done() == ["buy milk"]

def test_unknown_id_raises():
    t = _mod.TodoList()
    with pytest.raises(KeyError):
        t.complete(999)
