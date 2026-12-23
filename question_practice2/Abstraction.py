# from abc import ABC, abstractmethod

# class Animal(ABC):

#     @abstractmethod
#     def sound(self):
#         pass


# class Dog(Animal):

#     def sound(self):
#         print("Dog Bark")


# class Cat(Animal):

#     def sound(self):
#         print("Cat meows")


# d = Dog()
# d.sound()

# c = Cat()
# c.sound()

# from abc import ABC, abstractmethod

# class Account(ABC):

#     def __init__(self, balance):
#         self.balance = balance

#     @abstractmethod
#     def deposit(self, amount):
#         pass

#     @abstractmethod
#     def withdraw(self, amount):
#         pass


# class BankAccount(Account):

#     def deposit(self, amount):
#         if amount > 0:
#             self.balance += amount
#             print("Amount deposited successfully")
#         else:
#             print("Invalid amount")

#     def withdraw(self, amount):
#         if amount > 0 and amount <= self.balance:
#             self.balance -= amount
#             print("Amount withdrawn successfully")
#         else:
#             print("Insufficient balance or invalid amount")

#     def show_balance(self):
#         print("Available Balance:", self.balance)


# b1 = BankAccount(5000)

# b1.deposit(2000)
# b1.withdraw(1000)
# b1.show_balance()

from abc import ABC, abstractclassmethod

class BankAccount(ABC):

    @abstractclassmethod
    def bank_info(self):
        pass


class SBI(BankAccount):

    @classmethod
    def bank_info(self):
        print("Bank Name: State Bank of India")
        print("Account Type: Savings Account")


SBI.bank_info()