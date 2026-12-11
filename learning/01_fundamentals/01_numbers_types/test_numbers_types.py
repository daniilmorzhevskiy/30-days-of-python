import importlib.util as _ilu, os, pathlib
# Load the sibling under test by file path: task.py by default, or solution.py
# when USE_SOLUTION=1. Path-based loading avoids module-name clashes between the
# many identically named task.py/solution.py files across the tree.
_here = pathlib.Path(__file__).resolve().parent
_name = "solution" if os.getenv("USE_SOLUTION") else "task"
_spec = _ilu.spec_from_file_location(f"{_here.name}__{_name}", _here / f"{_name}.py")
_mod = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_mod)


def test_c_to_f():
    assert _mod.celsius_to_fahrenheit(0) == 32.0
    assert _mod.celsius_to_fahrenheit(100) == 212.0

def test_f_to_c():
    assert _mod.fahrenheit_to_celsius(32) == 0.0
    assert _mod.fahrenheit_to_celsius(212) == 100.0

def test_returns_float():
    assert isinstance(_mod.celsius_to_fahrenheit(37), float)

def test_round_trip():
    assert abs(_mod.fahrenheit_to_celsius(_mod.celsius_to_fahrenheit(21)) - 21) < 0.01
