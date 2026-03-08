from abc import ABC, abstractmethod
import sys

#Abstraction
class TaxBase(ABC):

    TAX_BRACKETS = [
        (0,          150_000,    0.00),
        (150_001,    300_000,    0.05),
        (300_001,    500_000,    0.10),
        (500_001,    750_000,    0.15),
        (750_001,  1_000_000,    0.20),
        (1_000_001,2_000_000,    0.25),
        (2_000_001,5_000_000,    0.30),
        (5_000_001,float('inf'), 0.35),
    ]

    @abstractmethod
    def calculate_tax(self) -> float:
        pass

    @abstractmethod
    def effective_rate(self) -> float:
        pass


#Inheritance + Encapsulation
class ThaiTaxPayer(TaxBase):
    def __init__(self, annual_income: float):
        if annual_income < 0:
            raise ValueError("income must'n negative")
        self.__income = annual_income   # private

#Encapsulation — getter + setter
    @property
    def income(self):
        return self.__income

    @income.setter
    def income(self, value: float):
        if value < 0:
            raise ValueError("income must'n negative")
        self.__income = value

#Polymorphism
    def calculate_tax(self) -> float:
        remaining = self.__income
        tax = 0.0
        for low, high, rate in self.TAX_BRACKETS:
            if remaining <= 0:
                break
            bracket = min(remaining, high - low + 1)
            tax += bracket * rate
            remaining -= bracket
        return round(tax, 2)

    def effective_rate(self) -> float:
        if self.__income == 0:
            return 0.0
        return round(self.calculate_tax() / self.__income * 100, 2)

    def summary(self) -> None:
        tax  = self.calculate_tax()
        rate = self.effective_rate()
        print(f"Annual income: {self.__income:>12,.2f} BAHT") #รายได้ต่อปี
        print(f"Tax rate: {rate:>11.2f} %")
        print(f"Tax payable: {tax:>12,.2f} BATH")

if __name__ == "__main__":
    income = float(input("Enter annual income: "))
    tp = ThaiTaxPayer(income)
    tp.summary()