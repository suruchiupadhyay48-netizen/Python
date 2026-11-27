
# ==================================================
# Python If-Else Practice Questions
# Author: Suruchi Upadhyay
# Topic: Conditional Statements
# ==================================================


# Q1. Check Even or Odd Number

num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


# ==================================================


# Q2. Check Positive, Negative or Zero

num = int(input("Enter a number: "))

if num > 0:
    print("Positive Number")
elif num < 0:
    print("Negative Number")
else:
    print("Zero")


# ==================================================


# Q3. Find the Greatest Number Between Two Numbers

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print("A is greater")
elif b > a:
    print("B is greater")
else:
    print("Both numbers are equal")


# ==================================================


# Q4. Check Voting Eligibility

age = int(input("Enter your age: "))

if age >= 18:
    print("Eligible for Voting")
else:
    print("Not Eligible for Voting")


# ==================================================


# Q5. Check Username and Password

username = "suruchi"
password = "python123"

user_name = input("Enter your username: ")
user_password = input("Enter your password: ")

if username == user_name and password == user_password:
    print("Login Successful")
else:
    print("Invalid Username or Password")


# ==================================================


# Q6. Check Student Pass or Fail

# Passing Marks = 40

marks = int(input("Enter your marks: "))

if marks >= 40:
    print("Pass")
else:
    print("Fail")


# ==================================================


# Q7. Check Divisibility by 5

num = int(input("Enter a number: "))

if num % 5 == 0:
    print("Divisible by 5")
else:
    print("Not Divisible by 5")


# ==================================================


# Q8. Calculate Student Grade

marks = int(input("Enter your marks: "))

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
elif marks >= 40:
    print("Grade D")
else:
    print("Fail")


# ==================================================


# Q9. Find the Greatest Among Three Numbers

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a > b and a > c:
    print("A is Greatest")
elif b > a and b > c:
    print("B is Greatest")
elif c > a and c > b:
    print("C is Greatest")
else:
    print("Some numbers are equal or all numbers are equal")


# ==================================================


# Q10. Check Leap Year

year = int(input("Enter a year: "))

if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    print("Leap Year")
else:
    print("Not a Leap Year")


# ==================================================
# End of If-Else Practice
# ==================================================
