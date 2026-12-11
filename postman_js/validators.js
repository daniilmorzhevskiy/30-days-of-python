// YOUR FILE. Implement these pure helpers, then run:
//   node --test postman_js/validators.test.js
// They capture the same logic you'd put inside pm.test(...) blocks.

// Return true only for a 2xx status code.
function isSuccess(status) {
    throw new Error("not implemented");
}

// Return true if `obj` is a valid todo:
//   { id: integer, text: non-empty string, done: boolean }
function isValidTodo(obj) {
    throw new Error("not implemented");
}

// Given an array of todo objects, return the texts of the ones NOT done,
// preserving order.
function pendingTexts(todos) {
    throw new Error("not implemented");
}

module.exports = { isSuccess, isValidTodo, pendingTexts };
