name = ["suruchi","riya","priya","sudha","sneha"]

#for n in name:
    #print(n)
#print(name)

for a in range(len(name)):
    print(a,name[a])

student = {'name': 'suruchi','roll no': 101,'course':'dsda'}
student.pop("roll no")
print(student)


for key , value in student.items():
    print(key,value)

dict_items = {"name": "priya", "city": "delhi", "age": 25}
for key,value in dict_items.items():
    print(key,":", value)