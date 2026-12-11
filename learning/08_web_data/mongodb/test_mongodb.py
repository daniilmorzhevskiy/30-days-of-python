import importlib.util as _ilu, os, pathlib
# Load the sibling under test by file path: task.py by default, or solution.py
# when USE_SOLUTION=1. Path-based loading sidesteps module-name clashes between
# the many identically named task.py/solution.py files across the tree.
_here = pathlib.Path(__file__).resolve().parent
_name = "solution" if os.getenv("USE_SOLUTION") else "task"
_spec = _ilu.spec_from_file_location(f"{_here.name}__{_name}", _here / f"{_name}.py")
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)


def test_empty():
    assert _mod.build_filter() == {}

def test_name_and_age():
    assert _mod.build_filter(name="Ann", min_age=18) == {
        "name": "Ann", "age": {"$gte": 18}}

def test_tags_in():
    assert _mod.build_filter(tags=["a", "b"]) == {"tags": {"$in": ["a", "b"]}}
