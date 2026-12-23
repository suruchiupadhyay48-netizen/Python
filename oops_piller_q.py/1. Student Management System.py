# Create a class named Student with the attributes name, roll_number, and marks.
# 1. Student Management System
#  • Initialize the attributes using a constructor.
#  • Create a method display_details() to print student information.
# • Create a method calculate_grade() that returns a grade based on marks (A: 90–100, B: 75–89, C: 60–74, D: 40–59, F: below 40).
# • Create at least three Student objects and display their details and grades.
class Student:
    def __init__(self,name,roll_number,marks):
        self.name=name
        self.roll_number=roll_number
        self.marks=marks

    def display_details(self):
        print("=========Student details=========")
        print("Student Name =",self.name)
        print("Roll_number =",self.roll_number)
        print("Marks =" ,self.marks)
       

    def calculate_grade(self):
        if self.marks>90 and self.marks <100:
            print('Grade = A Grade')
        elif self.marks>75:
            print("Grade = B Grade")
        elif self.marks>60:
            print("Grade = C Grade")
        elif self.marks>40:
            print("Grade = D Grade")
        else:
            print("bchha your are fail  :")

s1=Student("Suruchi",1,95)
s2=Student("Komal",2,50)
s3=Student("Riya",3,30)

s1.display_details()
s1.calculate_grade()
# print("================================")
s2.display_details()
s2.calculate_grade()
# print("================================")
s3.display_details()
s3.calculate_grade()
# print("================================")
