# Q6. Encapsulation – ATM Machine

# Ek ATM class banao.

# Requirements:
# - Balance ko private variable banao.
# - __balance ka use karo.
# - deposit() method se amount add karo.
# - withdraw() method se amount deduct karo.
# - Direct balance access nahi hona chahiye.
# - Balance check karne ke liye getter method banao

class ATM:
    def __init__(self,balance):
        self.__balance=balance 
    def get_balance(self):
        return  self.__balance

    def deposit(self,amount)

    