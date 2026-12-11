# Mini project: Bank (compose objects)

Build a `Bank` that manages multiple accounts. You may reuse ideas from
`learning/03_oop/01_classes`.

- `open_account(owner, balance=0)` -> returns a new string account number
  ("1", "2", ...).
- `deposit(acc_no, amount)` / `withdraw(acc_no, amount)` -> adjust balance,
  raising `ValueError` on bad amounts / overdraft, `KeyError` on unknown account.
- `transfer(src, dst, amount)` -> atomic: if the withdraw fails, the deposit
  must not happen.
- `balance(acc_no)` -> current balance.

## Examples
```
bank = Bank()
a = bank.open_account("Ann", 100)
b = bank.open_account("Bob", 0)
bank.transfer(a, b, 40)
bank.balance(a) -> 60
bank.balance(b) -> 40
```
