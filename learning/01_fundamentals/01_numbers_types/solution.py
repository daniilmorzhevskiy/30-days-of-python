# Numeric types & arithmetic in Python.
# round()      -> https://docs.python.org/3/library/functions.html#round
# int/float    -> https://docs.python.org/3/library/stdtypes.html#numeric-types-int-float-complex
# true division (/) always yields float (PEP 238):
#   https://peps.python.org/pep-0238/

def celsius_to_fahrenheit(c):
    return round(c * 9 / 5 + 32, 2)

def fahrenheit_to_celsius(f):
    return round((f - 32) * 5 / 9, 2)
