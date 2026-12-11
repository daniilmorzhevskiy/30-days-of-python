# Generators: lazy sequences with `yield`; iterators and itertools.
# yield -> https://docs.python.org/3/reference/expressions.html#yield-expressions
# itertools.islice -> https://docs.python.org/3/library/itertools.html#itertools.islice
# generators guide -> https://realpython.com/introduction-to-python-generators/
from itertools import islice

def fib():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

def take(iterable, n):
    return list(islice(iterable, n))
