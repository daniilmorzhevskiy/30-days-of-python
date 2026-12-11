import importlib.util as _ilu, os, pathlib
# Load the sibling under test by file path: task.py by default, or solution.py
# when USE_SOLUTION=1. Path-based loading sidesteps module-name clashes between
# the many identically named task.py/solution.py files across the tree.
_here = pathlib.Path(__file__).resolve().parent
_name = "solution" if os.getenv("USE_SOLUTION") else "task"
_spec = _ilu.spec_from_file_location(f"{_here.name}__{_name}", _here / f"{_name}.py")
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)


def test_finds_emails():
    out = _mod.extract_emails("ping a@b.com and c.d+x@mail.co.uk!")
    assert out == ["a@b.com", "c.d+x@mail.co.uk"]

def test_none():
    assert _mod.extract_emails("no emails here") == []

def test_order_preserved():
    out = _mod.extract_emails("z@z.io then a@a.io")
    assert out == ["z@z.io", "a@a.io"]
