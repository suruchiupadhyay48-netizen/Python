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
    

    def deposit(self,amount):
        self.__balance = self.__balance+amount
        print("Deposit amount successfully",amount)
        print("Updated balance",self.__balance)

    def withdrawal(self,amount):
        if amount<=self.__balance:
            print("Withdrawal successfully",amount)
        else:
            print("Insufficient balance")

    

atm = ATM(5000)

atm.deposit(5000)
atm.withdrawal(3000)

print("Finale Balance:",atm.get_balance())

    