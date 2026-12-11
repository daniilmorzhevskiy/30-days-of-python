# fastapi_todo

```bash
pip install -r ../../../requirements.txt
uvicorn app:app --reload        # http://127.0.0.1:8000
# interactive auto-docs:        http://127.0.0.1:8000/docs
```

Run the tests (FastAPI `TestClient`, backed by httpx):
```bash
pytest advanced/api/fastapi_todo -v
```

Note how FastAPI uses **Pydantic models** for request/response validation and
generates OpenAPI docs for free — the main reasons it's a strong CV signal.

### Exercises
1. Add a `GET /todos?done=true` query param (typed `bool | None`).
2. Return 422 automatically by tightening the Pydantic model
   (`text: constr(min_length=1, max_length=200)`).

### Reference
- FastAPI tutorial — https://fastapi.tiangolo.com/tutorial/
- Testing — https://fastapi.tiangolo.com/tutorial/testing/
- Pydantic — https://docs.pydantic.dev/latest/
