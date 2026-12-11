> 📖 **Теория модуля:** [./THEORY.md](./THEORY.md) — прочти перед решением задач.

# Extract emails

Implement `extract_emails(text)` returning a list of email addresses found,
in order of appearance.

- Match `local@domain.tld` with a reasonable pattern.
- `local`: letters, digits, dot, underscore, plus, hyphen.
- `domain`: letters, digits, dot, hyphen; TLD at least 2 letters.

## Examples
```
extract_emails("ping a@b.com and c.d+x@mail.co.uk!")
  -> ["a@b.com", "c.d+x@mail.co.uk"]
extract_emails("no emails here") -> []
```
