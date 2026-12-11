"""The same in-memory todo API, in FastAPI."""
from fastapi import FastAPI, HTTPException
from fastapi.responses import Response
from pydantic import BaseModel

app = FastAPI(title="Todo API")

_todos: dict[int, dict] = {}
_state = {"next_id": 1}


class TodoIn(BaseModel):
    text: str


class Todo(BaseModel):
    id: int
    text: str
    done: bool


@app.post("/todos", response_model=Todo, status_code=201)
def create(todo: TodoIn):
    if not todo.text:
        raise HTTPException(status_code=400, detail="text is required")
    tid = _state["next_id"]
    _state["next_id"] += 1
    _todos[tid] = {"id": tid, "text": todo.text, "done": False}
    return _todos[tid]


@app.get("/todos", response_model=list[Todo])
def list_todos():
    return list(_todos.values())


@app.get("/todos/{tid}", response_model=Todo)
def get_todo(tid: int):
    if tid not in _todos:
        raise HTTPException(status_code=404)
    return _todos[tid]


@app.patch("/todos/{tid}", response_model=Todo)
def complete(tid: int):
    if tid not in _todos:
        raise HTTPException(status_code=404)
    _todos[tid]["done"] = True
    return _todos[tid]


@app.delete("/todos/{tid}", status_code=204)
def delete(tid: int):
    if tid not in _todos:
        raise HTTPException(status_code=404)
    del _todos[tid]
    return Response(status_code=204)
