from abc import ABC, abstractmethod

#abstraction
class BaseAccount(ABC):
    def __init__(self):
        self.__balance = 0.0 #encapsulation
        self.__total_donated = 0.0
        self.__withdrawals = [] 

    @property
    def balance(self):
        return self.__balance
    
    @property
    def total_donated(self):
        return self.__total_donated

    @property
    def withdrawals(self):
        return list(self.__withdrawals)

    def _update_balance(self, amount):
        self.__balance += amount

    def _add_donation(self, amount):
        self.__total_donated += amount

    def _add_withdrawal(self, amount, purpose):
        self.__withdrawals.append((amount, purpose))

    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount, purpose):
        pass

#inheritance
class TempleAccount(BaseAccount):
    def __init__(self):
        super().__init__()

    #polymorphism
    def deposit(self, amount):
        if amount <= 0:
            return "The amount must be greater than 0"
        self._update_balance(amount)
        self._add_donation(amount)
        return f"Accept donations {amount:,.2f} BAHT"

    def withdraw(self, amount, purpose):
        if amount < 0:
            return "The amount must be greater than 0"
        if amount > self.balance:
            return "Insufficient balance"
        self._update_balance(-amount)
        self._add_withdrawal(amount, purpose)
        return f"withdraw {amount:,.2f} BAHT FOR: {purpose}"

    def summary(self):
        print(f"total donated : {self.total_donated:>10,.2f} BAHT")
        print(f"withdraw list")
        for amount, purpose in self.withdrawals:
            print(f"{purpose:<20} {amount:>8,.2f} BAHT")
        total_out = sum(a for a, _ in self.withdrawals)
        print(f"total withdraw : {total_out:>10,.2f} BAHT")
        print(f"Net balance : {self.balance:>10,.2f} BAHT")


if __name__ == "__main__":
    wat = TempleAccount()

    print("\n DONATE (ENTER 0 FOR STOP)")
    while True:
        try: 
            amount = float(input("Donation amount: "))
            if amount == 0:
                break
            print(wat.deposit(amount))
        except ValueError:
            print("pls enter number")

    print("\n WITHDRAW (ENTER 0 FOR STOP)")
    while True:
        try:
            amount = float(input("Quantity withdrawn: "))
            if amount == 0:
                break
            purpose = input("FOR: ")
            print(wat.withdraw(amount, purpose))
        except ValueError:
            print("pls enter number")

    wat.summary()