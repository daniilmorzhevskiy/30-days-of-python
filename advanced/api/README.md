# advanced/api — build your own API

Two implementations of the **same** small REST API (an in-memory todo service),
so you can compare the two dominant Python web stacks:

- `flask_todo/` — Flask: minimal, synchronous, explicit. Start here.
- `fastapi_todo/` — FastAPI: type-hint driven, async-capable, auto OpenAPI docs.

Both expose:

| Method | Path | Meaning |
|--------|------|---------|
| POST   | `/todos` | create `{text}` -> 201 + todo |
| GET    | `/todos` | list all |
| GET    | `/todos/{id}` | fetch one -> 404 if missing |
| PATCH  | `/todos/{id}` | mark done |
| DELETE | `/todos/{id}` | remove -> 204 |

Tests use each framework's **test client** (no real server, no network), so
they run in CI. They `importorskip` the framework, so before
`pip install -r requirements.txt` they simply skip.

See each subfolder's README to run the real server and curl it.
