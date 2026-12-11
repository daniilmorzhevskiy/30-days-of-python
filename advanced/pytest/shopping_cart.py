"""A tiny domain object used to demonstrate pytest features."""


class Cart:
    def __init__(self):
        self._items = {}  # name -> (qty, unit_price)

    def add(self, name, qty, unit_price):
        if qty <= 0 or unit_price < 0:
            raise ValueError("qty must be > 0 and price >= 0")
        self._items[name] = (qty, unit_price)

    def total(self):
        return sum(qty * price for qty, price in self._items.values())

    def apply_discount(self, fraction):
        """fraction in [0, 1]; returns discounted total."""
        if not 0 <= fraction <= 1:
            raise ValueError("fraction must be in [0, 1]")
        return self.total() * (1 - fraction)
