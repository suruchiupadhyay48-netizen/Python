#25. Write a program to calculate the total and average of 5 subject marks, then display the grade using conditional statements.

eng = int(input("enter eng mark:"))
hindi = int(input("enter hindi mark:"))
math = int(input("enter math mark:"))
art = int(input("enter art mark:"))
science = int(input("enter science mark:"))

total = 0
avg = 0


total = eng+hindi+math+art+science

avg = total/5
print("Total marks",total)
print("Total Average",avg)

if avg >= 90:
   print("A Grade")
elif avg >= 80:
   print("B Grade")
elif avg >= 70:
  print("C Grade")
elif avg <= 55:
  print("D Grade")
else:
  print("Fail")