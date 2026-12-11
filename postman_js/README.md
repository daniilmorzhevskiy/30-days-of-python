# postman_js — API testing with JavaScript (Postman)

Postman runs **JavaScript** in a request's *Scripts → Post-response* (older UI:
*Tests*) tab, using the built-in `pm` object, to assert on the response. This
folder teaches that JS, pairing naturally with the `advanced/api` service you
built in Python.

## What's here

```
postman_js/
  scripts/                 # paste-into-Postman examples (the pm.* API)
    status_and_body.js
    schema_validation.js
    chaining.js
  sample_collection.json   # import into Postman: 2 requests with tests
  validators.js            # YOUR file: pure JS validation helpers (stubs)
  validators.solution.js   # reference answer + doc links
  validators.test.js       # node:test suite -> red/green locally
```

## Two ways to run

**1. In Postman (the real thing)** — import `sample_collection.json`, point the
`baseUrl` variable at your running Flask/FastAPI server, and hit *Send*. The
`pm.test(...)` blocks show pass/fail. Or run headless with Newman:

```bash
npm install -g newman
newman run postman_js/sample_collection.json --env-var baseUrl=http://127.0.0.1:8000
```

**2. Locally, for fast feedback** — the `pm.*` object only exists inside
Postman, so to *learn the logic* you implement plain functions in
`validators.js` and check them with Node's built-in test runner (no deps):

```bash
node --test postman_js/validators.test.js
```

Stub -> all red. Implement -> green. Peek at `validators.solution.js` if stuck.

### Reference
- Writing tests (pm.test / pm.expect) — https://learning.postman.com/docs/tests-and-scripts/write-scripts/test-scripts/
- `pm` object API — https://learning.postman.com/docs/tests-and-scripts/write-scripts/postman-sandbox-api-reference/
- Chai assertion style (`pm.expect`) — https://www.chaijs.com/api/bdd/
- Newman (CLI runner) — https://learning.postman.com/docs/collections/using-newman-cli/command-line-integration-with-newman/
- Node test runner — https://nodejs.org/api/test.html
