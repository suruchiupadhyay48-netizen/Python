#3. Count Even and Odd Numbers
#Accept 10 integers from the user. Use a loop to count how many are even and how many are odd. Display both counts.

count = 0 
count2 = 0
for i in range(1,5):
 num = int(input("enter a number :"))
 if num%2 == 0:
   count = count + 1
   
 else:
   count2 = count2 + 1
   
print(count,num,"even")
print(count2,num,"odd")

