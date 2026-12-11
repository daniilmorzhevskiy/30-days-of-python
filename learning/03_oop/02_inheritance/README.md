> 📖 **Теория модуля:** [../THEORY.md](../THEORY.md) — прочти перед решением задач.

# Shapes (inheritance + polymorphism)

Implement a base class `Shape` with a method `area()` that raises
`NotImplementedError`, then two subclasses:

- `Rectangle(width, height)` -> `area() == width * height`
- `Circle(radius)` -> `area() == pi * radius**2`

All must share the `Shape` interface so a list of mixed shapes can be summed
by calling `.area()` on each (polymorphism).

## Examples
```
Rectangle(2, 3).area() -> 6
round(Circle(1).area(), 2) -> 3.14
```
