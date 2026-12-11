import importlib.util as _ilu, os, pathlib
# Load the sibling under test by file path: task.py by default, or solution.py
# when USE_SOLUTION=1. Path-based loading sidesteps module-name clashes between
# the many identically named task.py/solution.py files across the tree.
_here = pathlib.Path(__file__).resolve().parent
_name = "solution" if os.getenv("USE_SOLUTION") else "task"
_spec = _ilu.spec_from_file_location(f"{_here.name}__{_name}", _here / f"{_name}.py")
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)


def test_roundtrip(tmp_path):
    p = tmp_path / "data.txt"
    _mod.write_lines(p, ["a", "", "  ", "b"])
    assert _mod.count_nonblank(p) == 2

def test_overwrite(tmp_path):
    p = tmp_path / "data.txt"
    _mod.write_lines(p, ["x", "y", "z"])
    _mod.write_lines(p, ["only"])
    assert _mod.count_nonblank(p) == 1

def test_empty(tmp_path):
    p = tmp_path / "data.txt"
    _mod.write_lines(p, [])
    assert _mod.count_nonblank(p) == 0
