#==============================PYTHON PRACTICE QUESTIONS========================================#
'''
#1. Write a Python program to count how many integers, floats, strings, and boolean values are present in a list.

list = [23,76,55,55.00,87.88,54.33,'ram','neha','sita',"True","False"]
counts = {"int": 0, "float": 0, "str": 0, "bool": 0}
for x in list:
   if type(x) is int: counts["int"] += 1
   elif type(x) is str: counts["str"] +=1
   elif type(x) is float: counts["float"] +=1
   elif type(x) is bool: counts["bool"] +=1
print(counts)

#2. Create a list containing different data types. Remove all duplicate values without changing the original order.

list = [ 34, "suruchi" 
'''

#Validation the first name input

while True:

  firstName = input("Enter your first name :"))
   
  if all(char in string.ascil_letters for char in FirstName) and FirstName.listitle():
