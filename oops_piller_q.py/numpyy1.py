# import numpy
# print("numpy is working yahuuuuu")

# import array
# number = array.array('i',[10,20,30,"susruchi",40,50])
# number = array.array('i',sorted(number))
# print(number)

# Without NumPy:
num = [10,20,30,40,50]
result = []
for i in num:
    result.append(i*2)
print(result)

#with numpy
import numpy as np
number = np.array([20,30,40,60])
result = number*2
print(result)

