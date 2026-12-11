# Exceptions & EAFP ("easier to ask forgiveness than permission").
# errors tutorial -> https://docs.python.org/3/tutorial/errors.html
# EAFP vs LBYL    -> https://realpython.com/python-lbyl-vs-eafp/
# catching multiple exception types in one except clause (a tuple).

def get_in(data, path, default=None):
    current = data
    for key in path:
        try:
            current = current[key]
        except (KeyError, IndexError, TypeError):
            return default
    return current
