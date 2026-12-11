# Decorators: functions that wrap functions to add behavior.
# functools.wraps -> https://docs.python.org/3/library/functools.html#functools.wraps
# PEP 318 (decorators) -> https://peps.python.org/pep-0318/
# the built-in cache: functools.lru_cache ->
#   https://docs.python.org/3/library/functools.html#functools.lru_cache
# primer -> https://realpython.com/primer-on-python-decorators/
import functools

def memoize(func):
    cache = {}

    @functools.wraps(func)
    def wrapper(*args):
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]

    wrapper.cache = cache
    return wrapper
