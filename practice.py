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
 

