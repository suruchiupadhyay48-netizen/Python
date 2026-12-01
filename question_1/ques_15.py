#15. Write a program to calculate the factorial of a number using a for loop.


fact = int(input("enter number:"))

factorial = 1

for i in range(1,fact+1):
   factorial = factorial * i
   print(factorial)