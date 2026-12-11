import importlib.util as _ilu, os, pathlib
# Load the sibling under test by file path: task.py by default, or solution.py
# when USE_SOLUTION=1. Path-based loading avoids module-name clashes between the
# many identically named task.py/solution.py files across the tree.
_here = pathlib.Path(__file__).resolve().parent
_name = "solution" if os.getenv("USE_SOLUTION") else "task"
_spec = _ilu.spec_from_file_location(f"{_here.name}__{_name}", _here / f"{_name}.py")
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)


def test_numbers():
    assert _mod.dedupe([1, 1, 2, 3, 2, 1]) == [1, 2, 3]

def test_strings():
    assert _mod.dedupe(["a", "b", "a"]) == ["a", "b"]

def test_no_mutation():
    src = [1, 1, 2]
    _mod.dedupe(src)
    assert src == [1, 1, 2]

def test_empty():
    assert _mod.dedupe([]) == []
