#9. Write a simple calculator using if-elif-else. Accept two numbers and an operator (+, -, *, /). Handle division by zero.


num1 = int(input("Enter number:"))
op = input("enter op:")
num2 = int(input("Enter number:"))


if op == '+':
   print(num1 + num2)
elif op == '-':
   print(num1 - num2)
elif op == '*':
   print(num1 * num2)
elif op == '/'and num1!=0  and num2!=0:
   print(num1 / num2)
else:
   print("infinity")