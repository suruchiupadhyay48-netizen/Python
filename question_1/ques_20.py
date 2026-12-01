#20. Write a program to reverse a string using a for loop without using slicing.

word = str(input("enter:"))
rev = ""

for i in word:
  rev =  i + rev
print(rev) 