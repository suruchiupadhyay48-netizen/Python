#13. Write a program to print the multiplication table of a number entered by the user.
 
table = int(input("enter number:"))

for i in range(1, 11):
   print(table, "*",i,"=",table*i)