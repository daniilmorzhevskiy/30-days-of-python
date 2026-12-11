# Mini project: Todo list (model)

Build the data model behind a todo CLI. Implement a `TodoList` class:

- `add(text)` -> returns the new task's integer id (ids start at 1, increasing).
- `complete(task_id)` -> mark done; `KeyError` if id unknown.
- `pending()` -> list of texts of not-done tasks, in insertion order.
- `done()` -> list of texts of completed tasks, in insertion order.

Once this passes, wrapping it in an `argparse` CLI is a small step (see links).

## Examples
```
t = TodoList()
a = t.add("buy milk"); b = t.add("call mom")
t.complete(a)
t.pending() -> ["call mom"]
t.done()    -> ["buy milk"]
```
