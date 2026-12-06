#Q1. Right-Angled Number Triangle
# num = 5
# for i in range(1,5+1):
#     for j in range(num-1):
#         print(" ",end="")
#     for k in range(1,i+1):
#         print(k,end=" ")
#     print()


#Q2. Repeated Number Triangle

# n = 5
# for i in range(1,5+1):
#     for j in range(n-1):
#         print(" ",end="")
#     for k in range(1,i+1):
#         print(i,end=" ")
#     print()

#Q3. Inverted Number Triangle
# num = 6
# for i in range(1,num+1):
#     for j in range(1,num-i+2):
#         print(j,end=" ")
    
#     print()

#Q4. Inverted Star Triangle

# for i in range(0,5):
#     n = 5
#     for j in range(0,n-i):
#         print("* ",end="")
#     print()

#Q5. Right-Aligned Star Triangle

# num = int(input("enter:"))
# for i in range(1,num+1):
#     for j in range(num-i):
#           print(" ",end=" ")
#     for k in range(i):
#         print("*",end=" ")
#     print()


#Q6. Pyramid Pattern
# n = int(input("enter:"))

# for i in range(1,n+1):
#     for j in range(n-i):
#         print(" ",end="")
#     for k in range(i):
#             print("* ",end=" ")
#     print()

#Q7. Number Pyramid

# n = int(input("enter:"))

# for i in range(1,n+1):
#     for j in range(n-i):
#         print(" ",end="")
#     for k in range(1,i+1):
#         print(k,end=" ")
#     print()


#Q8. Diamond Star Pattern

# num=5
# for i in range(1,num+1):
#     for j in range(num-i):
#         print(" ",end="")
#     for k in range(i):
#            print("* ",end=" ")
#     print()

# for i in range(1,num+1):
#      for j in range(i):
#           print(" ",end="")
#      for k in range(num-i):
#           print("* ",end=" ")
#      print()

#Q9. Hollow Square Pattern

# n = 6
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if i ==1  or i == n or j == 1 or j == n:
#           print("*",end=" ")
#         else:
#           print(" ",end=" ")
#     print()

