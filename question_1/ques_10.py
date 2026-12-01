#10. Write a program to check whether three sides can form a valid triangle. If valid, identify whether it is equilateral, isosceles, or scalene.

a = int(input("enter:"))
b = int(input("enter:"))
c = int(input("enter:"))

if a == b == c:
   print("equilateral")
elif a == b or b == c or c == a:
   print(" isosceles")
else:
   print("scalene")