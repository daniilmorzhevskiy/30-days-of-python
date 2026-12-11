# flask_todo

```bash
pip install -r ../../../requirements.txt
# run the server:
flask --app app run --debug        # http://127.0.0.1:5000
# or: python app.py

curl -X POST localhost:5000/todos -H 'content-type: application/json' -d '{"text":"buy milk"}'
curl localhost:5000/todos
```

Run the tests (uses Flask's test client, no server needed):
```bash
pytest advanced/api/flask_todo -v
```

### Exercises
1. Add validation: reject `text` longer than 200 chars with 422.
2. Add `GET /todos?done=true` filtering.

### Reference
- Flask quickstart — https://flask.palletsprojects.com/en/stable/quickstart/
- Testing Flask — https://flask.palletsprojects.com/en/stable/testing/
- REST with Flask — https://realpython.com/flask-connexion-rest-api/
