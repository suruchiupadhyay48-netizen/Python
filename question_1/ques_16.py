#6. Write a program to count how many digits are present in a positive integer. (Hint: convert the number to a string and iterate over it, or use a loop with arithmetic.)

num = input("enter:")
number = str(num)
count = 0
for i in number:
 count= count + 1
 print(count)