f=open('file_@.py','a')

user = int(input(" Number Dalo :"))
user2 = int(input(" Dusra number dalo :"))
f.write(f' first number = {user}\n Second number = {user2}\n table between first number and second number \n ')
# f.write(" \n")
for i in range(user,user2+1):
    for j in range(1,11):
        print(f'{i} * {j} = {i*j}\n')

        f.write((f'{i} * {j} = {i*j} \n'))

    f.write(" \n")
