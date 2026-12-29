# Q1. Employee Payroll Management System
# Ek Employee class banao.

# Requirements:
# 1. Attributes: name, employee_id, salary.
# 2. Ek method calculate_salary() banao.
# 3. Manager aur Developer naam ki child classes banao.
# 4. Manager ko 20% bonus milega.
# 5. Developer ko 10% bonus milega.
# 6. Method overriding ka use karo.
# Expected: Dono employees ki final salary display honi chahiye.
# class Employee:
#     def __init__(self,name,employee_id,salary):
#         self.name=name
#         self.employee_id=employee_id
#         self.salary=salary
#     def calculate_salary(self):
#         return self.salary

# class Manager(Employee):
#     def calculate_salary(self):
        
#         bonus = self.salary * 20/100
#         return self.salary + bonus

# class Developer(Employee):
#     def calculate_salary(self):
#         b= self.salary * 10/100
#         return self.salary + b

# #objects
# emp1=Manager("Rahul",101,50000)
# emp2=Developer("Reena",102,40000)

# #Dispaly
# print("*********Employee Detail********")
# print("Manager Name :",emp1.name)
# print("Employee Id :",emp1.employee_id)
# print("Manager Salary :",emp1.calculate_salary())
    
# print("===============================")

# print("Developer Name :",emp2.name)
# print("Developer Id :",emp2.employee_id)
# print("Developer Salary :",emp2.calculate_salary())

# Q2. Shopping Cart System
# Ek Product class aur ShoppingCart class banao.

# Requirements:
# 1. Product mein name, price aur quantity honi chahiye.
# 2. ShoppingCart mein multiple products store karo.
# 3. add_product() method banao.
# 4. remove_product() method banao.
# 5. calculate_total() method banao.
# 6. Agar total amount ₹5000 se zyada hai toh 10% discount do.
# Concept: Composition + Encapsulation.

class Product:
    def __init__(self,name,price,quantity):
        self.name=name
        self.price=price
        self.quantity=quantity


class ShoppingCart():
    def __init__(self):
        self.product = []

    def add_product(self,product):
        self.product.append(product)

    def remove_product(self,product):
        if product in self.product:
           self.product.remove(product)

    def calculate_total(self):
        total = 0
        for p in self.product:
            total = total + (p.price * p.quantity)
        return total

s1=Product("Laptop",80000,5)
s2=Product("Tablet",50000,3)
s3=Product("HeadPhone",5000,5)

cart = ShoppingCart()
cart.add_product(s2)
cart.add_product(s3)
cart.add_product(s2)

print("****List of Products*****")





# Composition Coding Practice
# Level 1 – Easy
# Q1. Mobile and Battery System
# Class 1: Battery
# - Attributes: capacity, battery_type
# - Method: show_battery()
# - Battery ki details print karo.
# Class 2: Mobile
# - Attribute: brand
# - Constructor ke andar Battery class ka object banao.
# - Method: show_mobile() banao.
# - Mobile brand aur battery details display karo.


# Q3. Vehicle Rental System
# Ek abstract class Vehicle banao.

# Requirements:
# 1. Attributes: vehicle_name, rent_per_day.
# 2. Abstract method calculate_rent(days) banao.
# 3. Child classes Car, Bike aur Truck banao.
# 4. Car par 15% extra service charge.
# 5. Bike par 5% extra service charge.
# 6. Truck par 20% extra service charge.
# Concept: Abstraction + Inheritance + Polymorphism.

class Vehicle:
    def __init__(self,vehicle_name,rent_per_day):
        self.vehicle_name=vehicle_name
        self.rent_per_day=rent_per_day

    def calculate_rent(self,days):
        return self.rent_per_day * days

class Car(Vehicle):
    def 
 
