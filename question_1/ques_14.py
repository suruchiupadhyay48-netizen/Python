#14. Write a program to calculate the sum of the first N natural numbers. Accept N from the user.

n = int(input("enter:"))
sum = 0
for i in range(1,n+1):
  sum = sum + i
  print(sum)