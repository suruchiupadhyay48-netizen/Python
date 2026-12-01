#24. Write a program to accept 10 numbers from the user and count how many are positive, negative, and zero.

count = 0 

for i in range(1,11):
  num =int(input("enter number:"))
  
  if num > 0:
     count += 1
     print(num,"is","positive")
  elif num < 0:
     print(num,"is","negative")
  else:
     print("zero")


