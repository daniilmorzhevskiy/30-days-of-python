> 📖 **Теория модуля:** [./THEORY.md](./THEORY.md) — прочти перед решением задач.

# Safe nested lookup

Implement `get_in(data, path, default=None)`.

- `data` is nested dicts/lists.
- `path` is a list of keys/indices to follow in order.
- Return the value at the path, or `default` if any step fails
  (missing key, bad index, wrong type).
- Must not let `KeyError`, `IndexError` or `TypeError` escape.

## Examples
```
get_in({"a": {"b": 1}}, ["a", "b"])        -> 1
get_in({"a": {"b": 1}}, ["a", "x"], 0)     -> 0
get_in({"a": [10, 20]}, ["a", 1])          -> 20
get_in(None, ["a"], "miss")                -> "miss"
```
