> 📖 **Теория модуля:** [../THEORY.md](../THEORY.md) — прочти перед решением задач.

# Point (dataclasses)

Use `@dataclass` to implement an immutable `Point(x, y)`.

- Must be `frozen=True` (hashable, immutable).
- Add a method `distance_to(other)` returning Euclidean distance (float).
- Equality and repr come for free from `@dataclass`.

## Examples
```
Point(0, 0) == Point(0, 0)        -> True
Point(0, 0).distance_to(Point(3, 4)) -> 5.0
hash(Point(1, 2))                 -> works (frozen => hashable)
```
