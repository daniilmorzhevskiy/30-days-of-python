# Memoize decorator

Implement a decorator `memoize(func)` that caches results by positional args,
so repeated calls with the same args don't recompute.

- Must preserve the wrapped function's `__name__` (use `functools.wraps`).
- Expose the cache as an attribute `.cache` (a dict) on the wrapper, so tests
  can inspect it.

## Examples
```
@memoize
def slow(n): ...
slow(10); slow(10)          # second call served from cache
slow.cache                   # {(10,): <result>}
```
