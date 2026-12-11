> 📖 **Теория модуля:** [../THEORY.md](../THEORY.md) — прочти перед решением задач.

# HTML tag builder (*args / **kwargs)

Implement `make_tag(name, *children, **attrs)` returning an HTML string.

- `name` is the tag name.
- positional `*children` are inner strings, concatenated in order.
- keyword `**attrs` become attributes `key="value"`, in the given order,
  separated by single spaces, rendered after the tag name.
- Attribute key `class_` renders as `class` (trailing underscore stripped),
  so you can pass reserved words.

## Examples
```
make_tag("p", "hi")                      -> '<p>hi</p>'
make_tag("a", "x", href="/", class_="b") -> '<a href="/" class="b">x</a>'
make_tag("br")                           -> '<br></br>'
```
