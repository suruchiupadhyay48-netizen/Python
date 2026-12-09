# Q3. Student Result Management

# Ek Student class banao.

# Requirements:
# - Student name aur 5 subjects ke marks lo.
# - calculate_total() method banao.
# - calculate_percentage() method banao.
# - grade() method banao.
# - 90% se above A grade, 75% se above B grade, 60% se above C grade, otherwise D grade.

class Student():

   def __init__(self,name,roll_no,math,hindi,english,science,sst,samester):
       self.name=name
       self.roll_no=roll_no
       self.math=math
       self.hindi=hindi
       self.english=english
       self.science=science
       self.sst=sst
       self.samester=samester
      

   def student_name(self):
        print( "Student_name",self.name)

   def show_roll_no(self):
       print("roll_no",self.roll_no)

   def hindi_maks(self):
       print("Hindi maks",self.hindi)

   def english_maks(self):
       print("English maks",self.english)

   def  science_maks(self):
       print("Science maks",self.science)

   def sst_maks(self):
       print("SST maksk",self.sst)

   def Samester(self):
       print("Samester",self.samester)

   def math_maks(self):
    print("Math maks",self.math)

   def report_card(self):
       self.student_name()
       self.show_roll_no()
       self.hindi_maks()
       self.english_maks()
       self.science_maks()
       self.sst_maks()
       self.Samester()
       self.math_maks()
   def total_marks(self):
       total = (self.math_maks+self.english_maks+self.hindi_maks+self.sst_maks+self.science_maks)
s1 = Student("suruchi",1,80,80,90,97,96,6)
s1.math_maks()
s1.total_marks()

               
     
     

#     def calculate_total(self):
#         total = sum(self.mark)
#         return total

#     def calculate_percentage(self):
#         percentage= self.calculate_total() / 5
#         return percentage

#     def grade(self):
#        if self.calculate_percentage()>  90 and self.calculate_percentage()<100:
#           print("A Grade")
#        elif self.calculate_percentage() > 75:
#           print("B Grade")
#        elif self.calculate_percentage() >60:
#           print("C Grade")
#        elif self.calculate_percentage() >50 and self.calculate_percentage()() <= 35:
#           print("D Grade")
#        else:
#           print("sorry bachha you are fail ")
# d1 = Student()

# print("total mark",d1.calculate_total())
# print("total percentage",d1.calculate_percentage())
# print("Total Grade",d1.grade())