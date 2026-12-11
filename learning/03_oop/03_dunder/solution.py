# Dunder (double-underscore) methods make objects behave like built-ins.
# data model -> https://docs.python.org/3/reference/datamodel.html#special-method-names
# __repr__ vs __str__ -> https://realpython.com/python-repr-vs-str/
import math

class Vector2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector2D(self.x + other.x, self.y + other.y)

    def __eq__(self, other):
        return isinstance(other, Vector2D) and (self.x, self.y) == (other.x, other.y)

    def __repr__(self):
        return f"Vector2D({self.x}, {self.y})"

    def __abs__(self):
        return math.hypot(self.x, self.y)
