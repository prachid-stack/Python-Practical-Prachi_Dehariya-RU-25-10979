# Name: Prachi Dehariya | Roll Number: RU-25-10979 | Unit: 3 | Question: 3.1


class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_number, holder, balance=0.0, overdraft_limit=0.0):
        if not self.validate_account_number(account_number):
            raise ValueError("Invalid account number")
        self._account_number = account_number
        self.holder = holder
        self.__balance = float(balance)
        self.overdraft_limit = float(overdraft_limit)
        self.history = [f"OPEN balance={self.__balance:.2f}"]
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(account_number):
        return (
            isinstance(account_number, str)
            and account_number.isalnum()
            and 6 <= len(account_number) <= 12
        )

    @classmethod
    def update_interest_rate(cls, new_rate):
        cls.interest_rate = float(new_rate)

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.__balance += amount
        self.history.append(f"DEPOSIT +{amount:.2f}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if self.__balance - amount < -self.overdraft_limit:
            raise ValueError("Overdraft limit exceeded")
        self.__balance -= amount
        self.history.append(f"WITHDRAW -{amount:.2f}")

    def transfer(self, target_account, amount):
        self.withdraw(amount)
        target_account.deposit(amount)
        self.history.append(f"TRANSFER_OUT -{amount:.2f} -> {target_account._account_number}")
        target_account.history.append(f"TRANSFER_IN +{amount:.2f} <- {self._account_number}")

    def get_balance(self):
        return self.__balance


if __name__ == "__main__":
    acc1 = BankAccount("ACC1001", "Prachi Dehariya", balance=5000, overdraft_limit=1000)
    acc2 = BankAccount("ACC1002", "Anugya", balance=2000)

    acc1.transfer(acc2, 1500)
    BankAccount.update_interest_rate(0.05)

    print("Total accounts:", BankAccount.total_accounts)
    print("Interest rate:", BankAccount.interest_rate)
    print("acc1 balance:", acc1.get_balance())
    print("acc2 balance:", acc2.get_balance())
    print("acc1 history:", acc1.history)
    