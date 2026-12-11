import importlib.util as _ilu, os, pathlib
# Load the sibling under test by file path: task.py by default, or solution.py
# when USE_SOLUTION=1. Path-based loading sidesteps module-name clashes between
# the many identically named task.py/solution.py files across the tree.
_here = pathlib.Path(__file__).resolve().parent
_name = "solution" if os.getenv("USE_SOLUTION") else "task"
_spec = _ilu.spec_from_file_location(f"{_here.name}__{_name}", _here / f"{_name}.py")
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)


def test_caches_result():
    calls = []

    @_mod.memoize
    def f(n):
        calls.append(n)
        return n * 2

    assert f(10) == 20
    assert f(10) == 20
    assert calls == [10]          # computed only once

def test_preserves_name():
    @_mod.memoize
    def my_func(x):
        return x
    assert my_func.__name__ == "my_func"

def test_cache_exposed():
    @_mod.memoize
    def g(x):
        return x + 1
    g(5)
    assert g.cache == {(5,): 6}
