# Functions, recursion vs iteration, input validation.
# def & return -> https://docs.python.org/3/tutorial/controlflow.html#defining-functions
# math.factorial (the batteries-included version) ->
#   https://docs.python.org/3/library/math.html#math.factorial
# recursion limits -> https://realpython.com/python-recursion/

def factorial(n):
    if n < 0:
        raise ValueError("n must be non-negative")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
