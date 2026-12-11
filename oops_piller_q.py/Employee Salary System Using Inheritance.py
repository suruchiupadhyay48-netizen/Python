# 3. Employee Salary System Using Inheritance
# Create a base class named Employee with attributes name and employee_id, and a method calculate_salary().
# Create two child classes:
# • FullTimeEmployee: calculate salary using a fixed monthly salary.
# • PartTimeEmployee: calculate salary using hours worked × hourly rate.
# Override calculate_salary() in both child classes. Create objects of both types and display their salaries.

class Employee:
    def __init__(self,name,emp_id):
     self.name=name
     self.emp_id=emp_id
    def calculate_salary(self):
       pass
       
#child class 1
class FullTimeEmployee(Employee):
    def __init__(self, name, emp_id,monthly_salary):
       super().__init__(name, emp_id)
       self.monthly_salary=monthly_salary

    def calculate_salary(self):
       return super().calculate_salary()

#child class 2
class PartTimeEmployee(Employee):
   def __init__(self, name, emp_id,hours_workes,hourly_rate):
      super().__init__(name, emp_id)
      self.hours_workes=hours_workes
      self.hourly_rate=hourly_rate
   def calculate_salary(self):
       return super().calculate_salary()

   #creating objects

emp1 = FullTimeEmployee("Suruchi",101,60000)
emp2 = PartTimeEmployee("Riya",102,100,200)

   # Displaying Salaries

print("Full Time Employee")
print("Name:", emp1.name)
print("Employee ID:", emp1.emp_id)
print("Salary:", emp1.calculate_salary())

print("----------------------")

print("Part Time Employee")
print("Name:", emp2.name)
print("Employee ID:", emp2.emp_id)
print("Salary:", emp2.calculate_salary())
