# dataclasses: boilerplate-free classes with auto __init__/__repr__/__eq__.
# dataclasses -> https://docs.python.org/3/library/dataclasses.html
# frozen & hashable -> https://docs.python.org/3/library/dataclasses.html#frozen-instances
# guide -> https://realpython.com/python-data-classes/
import math
from dataclasses import dataclass

@dataclass(frozen=True)
class Point:
    x: float
    y: float

    def distance_to(self, other):
        return math.hypot(self.x - other.x, self.y - other.y)
