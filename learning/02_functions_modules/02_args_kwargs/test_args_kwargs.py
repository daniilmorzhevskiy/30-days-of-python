import importlib.util as _ilu, os, pathlib
# Load the sibling under test by file path: task.py by default, or solution.py
# when USE_SOLUTION=1. Path-based loading sidesteps module-name clashes between
# the many identically named task.py/solution.py files across the tree.
_here = pathlib.Path(__file__).resolve().parent
_name = "solution" if os.getenv("USE_SOLUTION") else "task"
_spec = _ilu.spec_from_file_location(f"{_here.name}__{_name}", _here / f"{_name}.py")
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)


def test_simple():
    assert _mod.make_tag("p", "hi") == "<p>hi</p>"

def test_attrs_and_children():
    assert _mod.make_tag("a", "x", href="/", class_="b") == '<a href="/" class="b">x</a>'

def test_no_children():
    assert _mod.make_tag("br") == "<br></br>"

def test_multiple_children():
    assert _mod.make_tag("div", "a", "b", "c") == "<div>abc</div>"
