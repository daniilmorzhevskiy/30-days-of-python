# List / dict comprehensions: declarative transforms with a filter.
# comprehensions -> https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions
# dict comprehensions -> https://peps.python.org/pep-0274/
# guide -> https://realpython.com/list-comprehension-python/

def squares_of_evens(nums):
    return [n * n for n in nums if n % 2 == 0]

def invert(d):
    return {v: k for k, v in d.items()}
