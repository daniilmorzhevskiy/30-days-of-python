# Generators

Implement:

- `fib()` -> an **infinite** generator yielding 0, 1, 1, 2, 3, 5, ...
- `take(iterable, n)` -> a list of the first `n` items from any iterable
  (works on infinite generators).

## Examples
```
take(fib(), 7) -> [0, 1, 1, 2, 3, 5, 8]
take(range(100), 3) -> [0, 1, 2]
```
