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
pytest.importorskip("bs4")

HTML = '''
<ul>
  <li><a href="/a">A</a></li>
  <li><a>no href</a></li>
  <li><a href="https://x.io/b">B</a></li>
</ul>
'''

def test_extracts_in_order():
    assert _mod.extract_links(HTML) == ["/a", "https://x.io/b"]

def test_no_links():
    assert _mod.extract_links("<p>nothing</p>") == []
