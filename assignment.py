#========================PYTHON PROGRAMMING ASSIGNMENT=======================
#--------------------------------------------
#Topic: Conditional Statements and for Loops
#--------------------------------------------
'''
#Section A – Conditional Statements (if, elif, else)
#1-Write a program to check whether a number entered by the user is positive, negative, or zero.

number = int(input("Enter a number"))

if number > 0:
  print("positive")
elif number < 0:
  print("negative")
else:
  print("zero")
'''
'''
#2.Write a program to check whether a number is even or odd.

number = int(input("Enter a number:"))

if number %2 == 0:
   print("Even")
else:
   print("odd")
'''
'''
#3.Write a program to find the largest of three numbers entered by the user.

num1 = int(input("Enter a number:"))#5
num2 = int(input("Enter a number:"))#6
num3 = int(input("Enter a number:"))#3

if num1 > num2 and num1 > num3:
   print( num1, "greatest number")
elif num2 > num1 and num2 > num3:
   print(num2," greater number")
elif num3 > num1 and num3 > num2:
   print(num3,"greater number")
else:
   print("equal number")
'''
'''
#4.Write a program to check whether a given year is a leap year.

number = int(input("Enter a number:"))

if number %400 == 0 or number %4 == 0:
   print("leap year")
else:
   print("it is not leap year")
'''
'''
#5.Write a program that accepts a student's marks and displays the grade using the following rules: 90–100 = A,80–89 = B, 70–79 = C, 60–69 = D, below 60 = Fail. Also validate that marks are between 0 and 100.

mark = int(input("Enter your mark"))
if mark < 100 and mark > 0:
 if mark >= 90: 
   print(" A Grade")
 elif mark >= 80:
   print("B Grade")
 elif mark >=70:
   print("C Grade")
 elif mark >= 60:
   print("D Grade")
 else:
   print("fail")
else:
   print("invalid number")

'''
'''
#6.Write a program to check whether a character entered by the user is a vowel or consonant.

characters = str(input("Enter a character"))
if characters in ['a','e','i','o','u']:
#if characters == 'a' or characters == 'e' or characters == 'i' or characters == 'o' or characters == 'u':
   print("vowel")
else:
   print("cosonent") 
'''
'''
#7.Write a program to calculate the electricity bill using these slabs: first 100 units at ■5/unit, next 100 units at ■7/unit, and units above 200 at ■10/unit.

units = int(input("Enter units: "))
 
if units <= 100:
   bill = units * 5
elif units <= 200:
   bill = 






'''
#8.Write a program to check whether a person is eligible to vote. Accept age as input and display an appropriatemessage

age = int(input("Enter a age="))

if age >= 18:
   print("eligible to vote")
else:
   print(" not eligible for vote")
'''

#9.Write a simple calculator using if-elif-else. Accept two numbers and an operator (+, -, *, /). Handle division byzero.

num1= int(input("Enter num: "))
op = input("Enter operator: "))
num2= int(input("Enter num: "))

if op == '+':
   sum= num1 + num2
   print(sum)
elif op == '-':
   m = num1 - num2
   print(m)
elif op == '*': 
   ml = num1 * num2
   print(ml)
elif op == '/' and  num1!=0 and num2!=0:
   d = num1 / num2 
   print(d)
else:
    print("infinity")


   



