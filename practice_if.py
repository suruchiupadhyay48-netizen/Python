#Q1. Electricity Bill Calculator
#Write a Python program to calculate an electricity bill according to the following rules:
#- Units up to 100: ₹5 per unit
#- Units from 101 to 200: ₹7 per unit
#- Units from 201 to 300: ₹10 per unit
#- Units above 300: ₹15 per unit


units = int(input("Enter units"))

if units <= 100:
  bill = units * 5
elif units <= 200:
  bill = units * 7
elif units <= 300:
  bill = units * 10
else:
  print("bill")