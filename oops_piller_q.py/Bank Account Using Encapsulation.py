# 2. Bank Account Using Encapsulation
# Create a class named BankAccount with a private attribute __balance.
# Requirements:
#  Initialize the account holder's name and opening balance through a constructor.
# • Create deposit(amount) and withdraw(amount) methods.
#  Do not allow zero or negative deposits/withdrawals.
# • Do not allow a withdrawal greater than the available balance.
# • Create a method get_balance() to return the current balance.

class BankAccount:
    
    def __init__(self,holder_name,opening_balance):
        self.holder_name=holder_name
        self.__balance=opening_balance


    def deposit(self,amount):
        if   amount<=0:
            print("Plz enter valid amount")
        else:
            self.__balance += amount
            print("Amount deposite successfully")
            print("Total amount =",self.__balance)

    def withdrawal(self,amount):
        if   amount<=0:
            print("Plz enter valid amount")
        elif amount > self.__balance:
            print("Insufficient balance") 
        else:
            self.__balance -= amount
            print("Withdrawal successfully") 
            print("Total amount =",self.__balance) 

    def get_balance(self):
        print("Account holder_name = ",self.holder_name)
        print("Account balance = ",self.__balance)
        return self.__balance
        

s1 = BankAccount("Suruchi",50000)

s1.deposit(5000)
s1.withdrawal(10000)
s1.get_balance()
# print("Check balance",s1.get_balance())
