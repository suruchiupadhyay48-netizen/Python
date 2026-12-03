#6. Right-Angled Star Pattern
#Ask for the number of rows and print a right-angled triangle of stars. For example, for 4 rows: *, **, ***, ****.


n = int(input("enter:"))

for i in range(1,n+1):
  for j in range(i):
    print("*",end="")
  print()
    










