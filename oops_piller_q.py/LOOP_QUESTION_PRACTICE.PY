#Q1. Basic – for loop
#Ek Python program likho jo 1 se 10 tak saare numbers print kare
# for i in range(1,11):
#     print(i)

#Q2. Basic – while loop
#Ek program likho jo 10 se 1 tak reverse counting print kare.

# i = 10
# while i >= 1:
#     print(i)
#     i -= 1

# Q3. Intermediate – for loop
# Ek program likho jo user se ek number input le aur uska multiplication table print kare.
# Example: Input = 5

# user = int(input("Enter a number :"))

# for i in range(1,11):
#     print(f"{user} * {i} = {user*i}")

# user1 = int(input("Enter a number :"))
# user2 = int(input("Enter a number :"))
# for j in range(user1,user2+1):
#     print('======================')

#     for i in range(1,11):
#      print(j, "*", i , "=", j*i)
    
#     print()

 


# # Q4. Advanced – Nested Loop
# # Nested loop ka use karke ye pattern print karo:
# # *
# # **
# # ***
# # ****
# # *****

# for i in range(1,6):
#     for j in range(i):
#         print("*",end="")
#     print()

# # Q5. Advanced – Logic Building
# # Ek list di gayi hai:
# # numbers = [10, 25, 30, 45, 50, 65, 70, 85]


# # Loop ka use karke:
# # 1. Even numbers print karo.
# # 2. Odd numbers print karo.
# # 3. Even numbers ka total sum nikalo.
# # 4. Even aur odd numbers ki counting nikalo.

# number=  [10, 25, 30, 45, 50, 65, 70, 85]
# total = 0
# Even_count = 0
# Odd_Count = 0

# for i in number:
#     if i %2 == 0:
#         total += i
#         Even_count += 1
#         print(i,"=","Even")
#     else:
#         Odd_Count += 1
#         print(i,"=","Odd")

# print("Even Sum:", total)
# print("Even Count:",Even_count)
# print("Odd Count:", Odd_Count)        
    

# Q1. Armstrong Number
# User se ek number input lo aur check karo ki woh Armstrong number hai ya nahi.

# Example: 153
 
user = int(input("Enter a number :"))

total = 0
temp = user
power = len(str(user))

while temp > 0:
    digit = temp % 10
    total = total + digit ** power
    temp = temp // 10

if total == user:
    print("Armstrong Number")
else:
    print("Not Arstrong Number") 
        








