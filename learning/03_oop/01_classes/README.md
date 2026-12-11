> 📖 **Теория модуля:** [../THEORY.md](../THEORY.md) — прочти перед решением задач.

# BankAccount

Implement a `BankAccount` class.

- Constructor: `BankAccount(owner, balance=0)`.
- `deposit(amount)`: adds to balance; `amount` must be > 0 else `ValueError`.
- `withdraw(amount)`: subtracts; `amount` must be > 0 and <= balance,
  else `ValueError`.
- `balance` is readable as an attribute.

## Examples
```
acc = BankAccount("Ann", 100)
acc.deposit(50);  acc.balance  -> 150
acc.withdraw(30); acc.balance  -> 120
acc.withdraw(999)              -> ValueError
```
