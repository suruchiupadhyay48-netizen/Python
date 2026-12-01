#22. Write a program to check whether a number is prime. Use a for loop and a conditional statement.

num = int(input("Enter a number:"))

count = 0

for i in range(1, num+1):
 if num % i == 0:
  count += 1

if count == 2:
  print(i,"Prime number")
else:
  print(i,"Not prime")
 
