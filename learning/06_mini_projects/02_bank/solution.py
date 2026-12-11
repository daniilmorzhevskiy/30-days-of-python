# Object composition + invariants + atomic operations (check before mutating).
# composition over inheritance ->
#   https://realpython.com/inheritance-composition-python/

class Bank:
    def __init__(self):
        self._accounts = {}
        self._next = 1

    def open_account(self, owner, balance=0):
        acc_no = str(self._next)
        self._accounts[acc_no] = {"owner": owner, "balance": balance}
        self._next += 1
        return acc_no

    def deposit(self, acc_no, amount):
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self._accounts[acc_no]["balance"] += amount

    def withdraw(self, acc_no, amount):
        if amount <= 0:
            raise ValueError("withdrawal must be positive")
        acc = self._accounts[acc_no]
        if amount > acc["balance"]:
            raise ValueError("insufficient funds")
        acc["balance"] -= amount

    def transfer(self, src, dst, amount):
        # validate destination exists and withdraw first; deposit only if it succeeds
        if dst not in self._accounts:
            raise KeyError(dst)
        self.withdraw(src, amount)
        self.deposit(dst, amount)

    def balance(self, acc_no):
        return self._accounts[acc_no]["balance"]
