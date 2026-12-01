#1. Sum of Natural Numbers
#Ask the user for a positive integer n. Use a for loop to calculate and display the sum of numbers from 1 to n.

n = int(input("Enter number:"))
 sum = 0

if n > 0:
 

  for i in range(1,n+1):
     sum = sum + i
     print(sum,"positive")
else:
   print("plz enter postive no.")
  
 
