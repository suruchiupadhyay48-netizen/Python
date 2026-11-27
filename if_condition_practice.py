#Q1. Electricity Bill Calculator
#Write a Python program to calculate an electricity bill according to the following rules:
#- Units up to 100: ₹5 per unit
#- Units from 101 to 200: ₹7 per unit
#- Units from 201 to 300: ₹10 per unit
#- Units above 300: ₹15 per unit
#The program should calculate the bill using the applicable rate for the total units consumed.
























#Q2. Student Result and Grade
#Write a program that accepts marks in 5 subjects.
#- If any subject has marks below 0 or above 100, print "Invalid Marks".
#- If the total percentage is 90 or above, print "Grade A+".
#- If the percentage is 80 or above, print "Grade A".
#- If the percentage is 70 or above, print "Grade B".
#- If the percentage is 60 or above, print "Grade C".
#- If the percentage is 40 or above, print "Pass".
#- Otherwise, print "Fail".


eng = int(input("Enter agn mark: "))
hindi = int(input("Enter hindi mark: "))
math = int(input("Enter math mark: "))
science = int(input("Enter science mark: "))
art = int(input("Enter art mark: "))

total_mark = eng + hindi+math+science+art
percentage = total_mark/5

print("Total Marka", "=",total_mark)
print("Percentage","=",percentage)

if percentage >= 90:
  print("Grade A+")
elif percentage >= 70:
  print("Grade B")
elif percentage >= 60:
  print("Grade C")
elif percentage >=40:
 print("Pass")
else:
 print("Fail")





















