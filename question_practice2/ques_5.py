#5. Factorial of a Number
#Accept a non-negative integer and calculate its factorial using a loop. Handle 0 correctly.


fact = int(input("Enter:"))
factorial = 1

if fact < 0:
  print("not allowed")
else:
  for i in range(1,fact+1):
   factorial = factorial * i
   print(factorial)