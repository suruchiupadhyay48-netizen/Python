#2. Multiplication Table
#Accept an integer from the user and print its multiplication table from 1 to 10 using a loop.


num = int(input("enter:"))

for i in range(1,11):
   print(num,"*",i,"=",num*i)