#23. Write a program to print all prime numbers between 1 and N.

n = int(input("enter:"))
count = 0

for i in range(1,n+1):
    if n%i == 0:
     count += 1
     print(i,"prime")
    else:
     print(i,"no prime")