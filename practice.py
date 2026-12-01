'''
company = "itvedant it dsdaa"

counted=[]

for i in range(len(company)):
  count = 0
  
  if company[i] == " ":
    continue

  if company[i] in counted:
    continue


  for j in range(len(company)):
       if company[i] == company[j]:
          count += 1
  counted.append(company[i])

  print(company[i], "=", count)
'''
'''
fruit = {'apple','bnana'}
fruit.add(mango)
print(fruit)
'''

'''
2 set ,list,dict ko combine krna
'''

name = ['suruchi','riya','ruchi']+ ['priya','neeti','niya']
print(name)

name =  ['priya','neeti','niya']+{'name':'meena'}

list = [23,22,65,77,87,44]

def lenght(d_name):
   count = 0
   for i in d_name:
       if(i!=None)
    count+=1


























