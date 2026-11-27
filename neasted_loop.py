
'''
#Q1. Write a Python program to calculate the factorial of a number entered by the user.

number = int(input("Enter a number"))
factorial = 1 

for i in range(1,number+1):
   factorial = factorial*i
print(factorial)
'''
'''
#Q2. Write a program to calculate the sum of factorials from 1! to n!.

number = int(input("Enter a number"))
factorial = 1
sum = 0

for i in range(1, number+1):
  factorial = factorial*i
  sum = sum + factorial 
print(sum)
'''
'''
#Q3. Write a program to calculate the difference between the sum of factorials and the factorial of n.

number = int(input("Enter a number"))

factorial = 1
sum = 0
difference = 0 

for i in range(1, number+1):
  factorial = factorial*i
  sum = sum + factorial
  difference = sum - factorial
print(difference)
'''
'''
#Q4. Write a program to calculate the average of factorials from 1! to n!.

number = int(input("Enter a number:"))

factorial  = 1
sum = 0
avg = 0

for i in range(1,number+1):
   factorial = factorial*i
   sum = sum + factorial
avg = sum/number
print(avg)
'''
'''
#Q5. Write a program to print the factorial of every number from 1 to n.

num = int(input("Enter a number"))

factorial = 1

for i in range(1, num+1):
  factorial = factorial*i
print(i, "!=",factorial)
'''
'''
#Q6. Write a program to calculate the sum of even-number factorials from 1! to n!

num = int(input("Enter a number"))

factorial = 1
sum = 0

for i in range(1,num+1):
  factorial = factorial * i 
  
  if i %2 == 0:
    sum = sum + factorial
print("sum of even factorial =", sum)
'''

#Write a program to calculate the sum of odd-number factorials from 1! to n!.

num = int(input("Enter a number"))
 
factorial = 1
sum = 0 

for i in range(1, num+1):
   factorial = factorial * i
   if i % 2 != 0 :
     sum = sum + factorial
print("sum of odd factorial=",sum)
