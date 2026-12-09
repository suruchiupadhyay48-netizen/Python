# Q5. Method Overriding – Payment System
# Ek parent class Payment banao.

# Child classes:
# - CreditCard
# - UPI
# - NetBanking
# Har child class mein make_payment() method ko override karo aur alag payment message print karo.

class Payment:
    def make_payment(self):
       print("Processing Payment")
class credit_card(Payment):
    def make_payment(self):
        print("Payment through credit card")
class UPI(Payment):
    def make_payment(self):
        print("Payment through UPI")
class NetBanking(Payment):
    def make_payment(self):
        print("Payment through Net Banking")
class wallet(Payment):
    def make_payment(self):
        print("Save money in wallet")

#objects
p1 = credit_card()
p2 = UPI()
p3 = NetBanking()
p4 = wallet()
p1.make_payment()
p2.make_payment()
p3.make_payment()
p4.make_payment()
