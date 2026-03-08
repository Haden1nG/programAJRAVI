from abc import ABC, abstractmethod
import matplotlib.pyplot as plt
import subprocess

#abstraction
class Transaction(ABC):
    def __init__(self, amount, description):
        self._amount = amount
        self._description = description

    @abstractmethod
    def process(self):
        pass

    def get_amount(self):
        return self._amount

    def get_description(self):
        return self._description

#inheritance
class Income(Transaction):
    def process(self):
        return self._amount #เงินเข้า deposit method

class Expense(Transaction):
    def process(self):
        return -self._amount #เงินออก withdraw method

#Encapsulation
class Person:
    def __init__(self):
        self.__balance = 0
        self.__transactions = []

    def apply_transaction(self, transaction):
        self.__balance += transaction.process()
        self.__transactions.append(transaction)

    def get_balance(self):
        return self.__balance

    def get_summary(self):
        total_income = 0
        total_expense = 0

        for t in self.__transactions:
            if isinstance(t, Income):
                total_income += t.get_amount()
            elif isinstance(t, Expense):
                total_expense += t.get_amount()

        return total_income, total_expense


#Main
if __name__ == "__main__":
    acc = Person()
    #polymorphism
    t1 = Income(float(input("Enter monthly income: ")), "Income")
    t2 = Expense(float(input("Enter monthly expenses: ")), "Expense")

    Transaction = [t1, t2]

    for t in Transaction:
        acc.apply_transaction(t)

    total_income, total_expense = acc.get_summary()
    net_balance = acc.get_balance()
    annual_income = total_income * 12


    print(f"Total Income: {total_income}")
    print(f"Total Expense: {total_expense}")
    print(f"Net Balance: {net_balance}")
    print(f"Annual income: {annual_income}")


#make chart
    labels = ['Income\n(month)', 'Expense\n(month)', 'Net Balance\n(month)']
    values = [total_income, total_expense, net_balance]

    plt.figure(figsize=(7, 4.5))
    bars = plt.bar(labels, values,width=0.5, color=['#355872', '#7AAACE', '#9CD5FF'])
    plt.title('Financial Summary (MONTH)', fontsize=14)
    plt.ylabel('Amount (THB)', fontsize=12, labelpad=30)

    plt.ylim(0, max(values) * 1.15)

    for bar in bars:
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width() / 2,height,
            f"{height:.0f}", ha='center', va='bottom',
            fontsize=10
        )

    plt.grid(axis='y', linestyle='--', alpha=0.3)
    plt.gca().spines['top'].set_visible(False)
    plt.gca().spines['right'].set_visible(False)
    plt.tight_layout()
    plt.show()

subprocess.run(["python", "3program/second.py", str(annual_income)])