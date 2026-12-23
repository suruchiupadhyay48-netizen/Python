#Q1. Count Temperature Days
#Given a list of temperatures, count how many days had temperatures greater than 30°C.
# data = [25, 35, 40, 28, 32, 20, 38, 30]
# count = 0

# for i in data:
#     if i > 30:
#         count = count +1
# print(count)

#Q2. Find Second Highest Number
#Find the second highest distinct number from the given list. If it doesn't exist, print "No".

data = [10, 40, 20, 50, 30, 50]


unique = len(set(data))
data.sort()
if list(unique)>= 2:
    print(unique[-2])
else:
    print("No")