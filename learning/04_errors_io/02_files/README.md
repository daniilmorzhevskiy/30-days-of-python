> 📖 **Теория модуля:** [./THEORY.md](./THEORY.md) — прочти перед решением задач.

# File round-trip

Implement:

- `write_lines(path, lines)` -> write each string in `lines` as its own line
  (UTF-8). Overwrite if the file exists.
- `count_nonblank(path)` -> number of lines that are not empty/whitespace-only.

Tests use pytest's `tmp_path` fixture, so you never touch the real repo.

## Examples
```
write_lines(p, ["a", "", "  ", "b"])
count_nonblank(p) -> 2
```
