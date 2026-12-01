#4.Write a program to check whether a given year is a leap year.

year = int(input("Enter year: "))

if year % 400 == 0 or year % 4 == 0:
   print("leap year")
else:
  print("not a leap year")
 