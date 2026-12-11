# Functions are first-class objects: pass them, return them, build closures.
# first-class functions -> https://realpython.com/python-closures/
# functools.reduce (for folding) ->
#   https://docs.python.org/3/library/functools.html#functools.reduce

def compose(f, g):
    def h(x):
        return f(g(x))
    return h

def repeat(f, n):
    def applied(x):
        for _ in range(n):
            x = f(x)
        return x
    return applied
