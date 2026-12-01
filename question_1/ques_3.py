#3. Write a program to find the largest of three numbers entered by the user.

num1 = int(input("Enter a number:"))
num2 = int(input("Enter a number:"))
num3 = int(input("Enter a number:"))

if num1 > num2 and num1 > num3:
   print("num1 is largest number")
elif num2 > num3 and num2 > num1:
   print("num2 is largest number")
elif num3 > num1 and num3 > num2:
   print("num3 is largest number")
else:
   print("equal number")
   


