// Reference solution.
// Number.isInteger -> https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/isInteger
// typeof          -> https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/typeof
// Array.filter/map -> https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/filter

function isSuccess(status) {
    return status >= 200 && status < 300;
}

function isValidTodo(obj) {
    return (
        obj !== null &&
        typeof obj === "object" &&
        Number.isInteger(obj.id) &&
        typeof obj.text === "string" &&
        obj.text.length > 0 &&
        typeof obj.done === "boolean"
    );
}

function pendingTexts(todos) {
    return todos.filter((t) => !t.done).map((t) => t.text);
}

module.exports = { isSuccess, isValidTodo, pendingTexts };
