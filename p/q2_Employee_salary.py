# Q2. Employee Salary System

# Ek Employee class banao.

# Requirements:
# - Employee name, ID aur basic salary constructor mein lo.
# - calculate_salary() method banao.
# - HRA = Basic Salary ka 20%.
# - DA = Basic Salary ka 10%.
# - PF = Basic Salary ka 5%.
# - Final salary calculate karke print karo.

class Employee:
    def __init__(self,name,ID,basic_salary):
        self.name=name
        self.ID=ID
        self.basic_salary=basic_salary

    def HRA(self):
            return self.basic_salary *20/100

    def DA(self):
         return self.basic_salary *10/100

    def PF(self):
         return self.basic_salary * 5 /100
    
d1=Employee("riya",101,40000)

print("Employee name",d1.name)
print("HRA",d1.HRA())
print("DA",d1.DA())
print("PF",d1.PF())
d2=Employee("suruchi",102,50000)
print("Employee name",d2.name)
print("HRA",d2.HRA())
print("DA",d2.DA())
print("PF",d2.PF())