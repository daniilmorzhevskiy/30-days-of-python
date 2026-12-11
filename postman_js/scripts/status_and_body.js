// Post-response script for: POST {{baseUrl}}/todos  body {"text":"buy milk"}
// Paste into Postman's "Scripts -> Post-response" tab.

pm.test("status is 201 Created", function () {
    pm.response.to.have.status(201);
});

pm.test("response is JSON", function () {
    pm.response.to.be.json;
});

pm.test("body echoes the text and defaults done=false", function () {
    const body = pm.response.json();
    pm.expect(body.text).to.eql("buy milk");
    pm.expect(body.done).to.be.false;
    pm.expect(body.id).to.be.a("number");
});

pm.test("responds quickly (< 500ms)", function () {
    pm.expect(pm.response.responseTime).to.be.below(500);
});
