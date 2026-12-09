# Q1. Bank Account Management

# Ek BankAccount class banao.

# Requirements:
# - Constructor mein account holder name, account number aur balance lo.
# - deposit() method se money add karo.
# - withdraw() method se money withdraw karo.
# - Agar balance insufficient hai toh message print karo.
# - check_balance() method se current balance show karo.


class BankAccount:
    def __init__(self,holder_name,account_number,balance):
        self.holder_name=holder_name
        self.account_number=account_number
        self.balance=balance

    def deposite(self):
        user = int(input("Enter amount: "))
        if user > 0:
            self.balance = self.balance+user
            print("Money deposite successfully")
            print("Updated Balance",self.balance)
        else:
            print("Enter valid amount")
            print('------------------------------------')
    def withdrawl(self):
        user = int(input("Enter the amount"))
        if user >0:
            if self.balance>user:
               self.balance=self.balance-user
               print("Money withdrawl successfully!")
               print("Finaly Updated balance",self.balance)
            else:
                print("insificient balance")
        else:
            print("Plz Enter valid amount")
    def check_balance(self):
         print("total current balance",self.balance)

         print('----------------------------------------')


user_data= BankAccount("suruchi",12345,50000)

while True:
    print("Welcome your BanckAccount")
    print("Press 1. Deposite money")
    print("Press 2. Withdrawl money")
    print("press 3. Check balance")
    print("Press 4. Exite")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        user_data.deposite()
    elif choice == 2:
        user_data.withdrawl()
    elif choice == 3:
        user_data.check_balance()
    elif choice == 4:
        print("=====Exite=====")
        


user_data.deposite()
user_data.withdrawl()
user_data.check_balance()