// Node's built-in test runner + assert. No npm install needed (Node >= 18).
//   node --test postman_js/validators.test.js
// Set USE_SOLUTION=1 to test the reference implementation instead:
//   USE_SOLUTION=1 node --test postman_js/validators.test.js
const test = require("node:test");
const assert = require("node:assert/strict");

const target = process.env.USE_SOLUTION ? "./validators.solution.js" : "./validators.js";
const { isSuccess, isValidTodo, pendingTexts } = require(target);

test("isSuccess: 2xx is true", () => {
    assert.equal(isSuccess(200), true);
    assert.equal(isSuccess(201), true);
    assert.equal(isSuccess(299), true);
});

test("isSuccess: non-2xx is false", () => {
    assert.equal(isSuccess(404), false);
    assert.equal(isSuccess(500), false);
    assert.equal(isSuccess(199), false);
});

test("isValidTodo: accepts a well-formed todo", () => {
    assert.equal(isValidTodo({ id: 1, text: "a", done: false }), true);
});

test("isValidTodo: rejects malformed todos", () => {
    assert.equal(isValidTodo({ id: "1", text: "a", done: false }), false);
    assert.equal(isValidTodo({ id: 1, text: "", done: false }), false);
    assert.equal(isValidTodo({ id: 1, text: "a", done: "no" }), false);
    assert.equal(isValidTodo(null), false);
});

test("pendingTexts: keeps order, only not-done", () => {
    const todos = [
        { id: 1, text: "a", done: true },
        { id: 2, text: "b", done: false },
        { id: 3, text: "c", done: false },
    ];
    assert.deepEqual(pendingTexts(todos), ["b", "c"]);
});
