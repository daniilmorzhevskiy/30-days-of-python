"""In-memory todo REST API in Flask."""
from flask import Flask, jsonify, request, abort


def create_app():
    app = Flask(__name__)
    todos = {}
    state = {"next_id": 1}

    @app.post("/todos")
    def create():
        data = request.get_json(silent=True) or {}
        text = data.get("text")
        if not text:
            abort(400, description="field 'text' is required")
        tid = state["next_id"]
        state["next_id"] += 1
        todos[tid] = {"id": tid, "text": text, "done": False}
        return jsonify(todos[tid]), 201

    @app.get("/todos")
    def list_todos():
        return jsonify(list(todos.values()))

    @app.get("/todos/<int:tid>")
    def get_todo(tid):
        if tid not in todos:
            abort(404)
        return jsonify(todos[tid])

    @app.patch("/todos/<int:tid>")
    def complete(tid):
        if tid not in todos:
            abort(404)
        todos[tid]["done"] = True
        return jsonify(todos[tid])

    @app.delete("/todos/<int:tid>")
    def delete(tid):
        if tid not in todos:
            abort(404)
        del todos[tid]
        return "", 204

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
