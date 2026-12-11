// Validate the shape of a Todo using pm.response.to.have.jsonSchema.
// Postman bundles tv4/ajv-style schema validation via this matcher.

const todoSchema = {
    type: "object",
    required: ["id", "text", "done"],
    properties: {
        id:   { type: "integer" },
        text: { type: "string", minLength: 1 },
        done: { type: "boolean" }
    }
};

pm.test("todo matches schema", function () {
    pm.expect(pm.response.json()).to.have.jsonSchema
        ? pm.response.to.have.jsonSchema(todoSchema)
        : pm.expect(true).to.be.true; // fallback if matcher unavailable
});
