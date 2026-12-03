#8. Number Triangle
#For n rows, print the pattern shown for n = 4: 1 / 1 2 / 1 2 3 / 1 2 3 4.


n = int(input("enter:"))

for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()


'''
n = int(input("enter:"))

for i in range(1,n+1):
    print(*range(1,i+1))
'''