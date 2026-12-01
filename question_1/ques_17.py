'''
#17. Write a program to print the following pattern for N rows:
*
**
***
****
*****
'''

n = int(input("enter:"))

for i in range(1,n+1):
  print("*"*i)