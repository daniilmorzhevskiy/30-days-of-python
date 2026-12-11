> 📖 **Теория модуля:** [../THEORY.md](../THEORY.md) — прочти перед решением задач.

# Vector2D (dunder / magic methods)

Implement a `Vector2D(x, y)` class with:

- `__add__`  -> component-wise addition, returns a new `Vector2D`
- `__eq__`   -> equal when both components equal
- `__repr__` -> `"Vector2D(1, 2)"`
- `__abs__`  -> Euclidean length (float)

## Examples
```
Vector2D(1, 2) + Vector2D(3, 4) == Vector2D(4, 6)   -> True
repr(Vector2D(1, 2))                                -> "Vector2D(1, 2)"
abs(Vector2D(3, 4))                                 -> 5.0
```
