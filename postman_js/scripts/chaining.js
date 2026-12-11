// Request chaining: save a value from one response, reuse it in the next.
// On the CREATE request's post-response script, stash the new id:

const created = pm.response.json();
pm.collectionVariables.set("lastTodoId", created.id);

pm.test("captured new id", function () {
    pm.expect(pm.collectionVariables.get("lastTodoId")).to.be.a("number");
});

// Then a later request can use {{lastTodoId}} in its URL, e.g.
//   GET {{baseUrl}}/todos/{{lastTodoId}}
// and assert on it:
//
//   pm.test("fetched the one we just created", function () {
//       pm.expect(pm.response.json().id)
//         .to.eql(Number(pm.collectionVariables.get("lastTodoId")));
//   });
