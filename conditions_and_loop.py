#===============Combining Conditions and for Loops====================

'''
#21.Write a program to print all numbers between 1 and 100 that are #divisible by both 3 and 5

number = int(input("Enter a number: "))

if number%3 == 0 and number%5 == 0:
    print("divisible by both 3 and 5")
else:
    print("not divisible")
'''
'''
#22.Write a program to check whether a number is prime. Use a for loop #and a conditional statement.

num = int(input("Enter a number:"))

count = 0

for i in range(1, num+1):
 if num % i == 0:
  count += 1

if count == 2:
  print("Prime number")
else:
  print("Not prime")
'''

#23.Write a program to print all prime numbers between 1 and N.