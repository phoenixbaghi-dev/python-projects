class BalanceException(Exception):
    pass


class BankAccount:

    def __init__(self, initalAmount, actname):
        self.balance = initalAmount
        self.name = actname
        print(f"\nAccount {self.name} created.\nBalance = {self.balance:.2f}")

    def getBalance(self):
        print(f"\nAccount {self.name} balance = {self.balance:.2f}")

    def deposit(self, amount):
        self.balance = self.balance + amount
        print(f"\nDeposit completed.")
        self.getBalance()

    def checktn(self, amount):
        if self.balance >= amount:
            return
        else:
            raise BalanceException(
                f"sorry account {self.name} only has balance of ${self.balance}")

    def withraw(self, amount):
        try:
            self.checktn(amount)
            self.balance = self.balance - amount
            print("\nwithdraw is completed")
            self.getBalance()
        except BalanceException as error:
            print(f"\nwithdraw is intrrupted: {error}")

    def transfer(self, amount, accname):
        try:
            print("\n************\nTransfer started")
            self.checktn(amount)
            self.withraw(amount)
            accname.deposit(amount)
            print("\n********** \nTransfer completed")

        except BalanceException as error:
            print(f"\ntransfer is intrrupted: {error}")


class IntrestRewardAccount(BankAccount):
    def deposit(self, amount):
        self.balance += (amount * 1.05)
        print("\nDeposit completed.")
        self.getBalance()


class Savingacc(IntrestRewardAccount):
    def __init__(self, initalAmount, actname):
        super().__init__(initalAmount, actname)
        self.fee = 5

    def transfer(self, amount, accname):
        try:
            print("\n************\nTransfer started")
            self.checktn(amount + self.fee)
            self.withraw(amount + self.fee)
            accname.deposit(amount)
            print("\n********** \nTransfer completed")
        except BalanceException as error:
            print(f"\nTransfer intrrupted : {error}")
