#8. Write a program to check whether a person is eligible to vote. Accept age as input and display an appropriate message

age = int(input("enter age:"))

if age >= 18:
   print("eligible")
else:
   print("not eligible")