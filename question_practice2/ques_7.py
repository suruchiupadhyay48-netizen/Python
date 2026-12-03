#7. Inverted Star Pattern
#Ask for the number of rows and print an inverted right-angled triangle of stars

num = int(input("enter:"))

for i in range(0,num,-1):
    for j in range(i):
        print("*",end="")
    print()