#9. Repeated-Number Triangle
#For n rows, print: 1 / 2 2 / 3 3 3 / 4 4 4 4. The value in each row should equal the row number.

num = int(input("enter:"))

for i in range(1,num+1):
    for j in range(i+num+1):
      print(