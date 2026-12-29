# add = lambda a,b:(a+b)
# print(add(10,20))

# subtraction = lambda a,b,c: (a-b-c)
# print(subtraction(50,90,88))

# multiplication = lambda a,b: (a*b)
# print(multiplication(10,8))

# squre = lambda a:(a*a)
# print(squre(5))

# cube = lambda a: (a*a*a)
# print(cube(5))

# numbers = [10, 20, 30, 40, 50, 60]

# result = list(map(lambda x: x * 2, numbers))

# print(result)

num = [10,20,30,40,55,98]
result = list(filter(lambda x: x> 30,num))
print(result)

num = [10, 20, 30, 40, 55, 98]

result = list(map(lambda x: x * 2,
                  filter(lambda x: x > 30, num)))

print(result)

