
'''
#11.Write a program to print all numbers from 1 to 50 using a for loop

for i in range(1,3):

 start = int(input("Enter:"))
 end = int(input("Enter:"))

 for num in range(start,end+1):
    print(num)
'''
'''
#12.Write a program to print all even numbers between 1 and 100.
 
for i in range(1,101):
 if i%2 == 0:
  print(i,"even numbers")
'''
'''
#13.Write a program to print the multiplication table of a number entered by the user.

number = int(input("Enter a number"))

for i in range(1,11):
 print(number,"*",i,"=",number*i)
'''
'''
#14.Write a program to calculate the sum of the first N natural numbers. Accept N from the user.

N = int(input("Enter a number:" ))
sum = 0
for i in range(1,N+1):
  sum= sum + i
  print(sum)
'''
'''
#15.Write a program to calculate the factorial of a number using a for loop.

fact = int(input("Enter a number:"))
factorial = 1

for i in range(1,fact+1):
  factorial *= i
print(factorial)
'''
'''
#16.Write a program to count how many digits are present in a positive integer. (Hint: convert the number to astring and iterate over it, or use a loop with arithmetic.)


num = int(input("Enter a positive number"))
#count = len(str(num))
#print(count)

count = 0
   
while num > 0:
  count = count + 1
  num = num//10 
print(count)
'''

'''
#17.Write a program to print the following pattern for N rows:

*
**
***
****
*****

num = int(input("enter"))
for i in range(1,num+1):
 print("*" * i)
'''
'''
#18.Write a program to display the squares of numbers from 1 to N.

N = int(input("Enter a number"))


for i in range(1,N+1):
  print(i,"=", i**i)

'''
'''
#19.Write a program to find the sum of all odd numbers between 1 and N.

N = int(input("Enter a number:"))
sum = 0

for i in range(1,N+1):
  if i%2 !=0:
   print(i,"=", "odd hai")
   sum = sum +i
print("Sum of All odd numbers","=",sum)
'''


#20.Write a program to reverse a string using a for loop without using slicing.

word = input("Enter your word:")
rev = ""
for i in word:
   rev = i + rev
print(rev)








