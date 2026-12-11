# Inheritance, method overriding, polymorphism, abstract base interface.
# inheritance -> https://docs.python.org/3/tutorial/classes.html#inheritance
# abc module (formal abstract base classes) ->
#   https://docs.python.org/3/library/abc.html
import math

class Shape:
    def area(self):
        raise NotImplementedError

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2
