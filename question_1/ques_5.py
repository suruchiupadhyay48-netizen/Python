'''
5. Write a program that accepts a student's marks and displays the grade using the following rules: 90–100 = A,
80–89 = B, 70–79 = C, 60–69 = D, below 60 = Fail. Also validate that marks are between 0 and 100.
'''
marks = int(input("Enter marks:"))

if marks < 0 or marks > 100:
    print("Invalid marks")
elif marks >= 90:
   print("A Grade")
elif marks >= 80:
  print("B Grade")
elif marks >= 70:
  print("C Grade")
elif marks > 60 and marks < 69:
  print("D Grade")
else:
  print("Fail")

