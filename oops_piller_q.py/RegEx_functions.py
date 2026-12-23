# # #1- re.match():- ye kewal string ki starting me pattern match krta hai 

# import re
# text = "Python is easy"
# result = re.match("easy",text)
# print(result)

# # import re
# text = "python is easy"
# result= re.match("python",text)
# print(result.group())

# # #2- re.search:- pure string me kahi bhi pattern search krta hai , pehla match return krta hai 

# # import re
# data = "I am learning python "
# result = re.search("learning",data)
# print(result.group())

# # #3 re.findall():- sabhi matching value  ko list me return krta hai.
# # import re 
# # data = "My marks are 80,90,87,99"
# # result = re.findall('[a-zA-z0-9]/n',data)
# # print(result)

# import re
# name = "Suruchi upadhyay_12345609090"
# result = re.findall('\w+',name)  #letter digit underscore
# print(result)

# import re
# name = "Suruchi upadhyay 12345609090"
# result = re.findall(r'\d',name) #any digits[\d]
# print(result)  

# import re
# name = "Suruchi upadhyay 12345609090"
# result = re.findall(r'\D+',name) #any non digit
# print(result) 

# import re
# email = "suruchiupadhyay@456_$#gamil.com"
# result = re.findall(r'\S+',email) #
# print(result)

# #re.sub():- kisi matching pattern ko dusre text se replace krna.

# import re
# data = "today i'm learning java"
# result = re.sub("java","python",data)
# print(result)

# #re.slipt():- patter ke basis per string ko alg alga part me devide krta hai.

# import re 
# name= "Suruchi,Anshika,Meera,Neha"
# result= re.split(",",name)
# print(result)


