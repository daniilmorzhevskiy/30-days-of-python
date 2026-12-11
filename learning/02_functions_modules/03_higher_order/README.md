> 📖 **Теория модуля:** [../THEORY.md](../THEORY.md) — прочти перед решением задач.

# Function composition

Implement two higher-order functions:

- `compose(f, g)` -> a new function `h` such that `h(x) == f(g(x))`.
- `repeat(f, n)` -> a new function that applies `f` to its argument `n` times
  (`n >= 0`; `n == 0` returns the input unchanged).

## Examples
```
inc = lambda x: x + 1
double = lambda x: x * 2
compose(inc, double)(3)  -> 7      # inc(double(3)) = inc(6) = 7
repeat(inc, 3)(0)        -> 3
repeat(inc, 0)(5)        -> 5
```
