class Animal:

    def __init__(self,color,age,behaviour,type):
        self.__color=color
        self.__age=age
        self.__behaviour=behaviour
        self.__type=type

    def get_color(self):
        return self.__color
    def get_age(self):
            return self.__age
    def get_behaviour(self):
            return self.__behaviour
    def get_tyoe(self):
            return self.__type



    
    
        
s1 = Animal("red",10,"diurnal","pet")
color = s1.get_color()
print(color)
age = s1.get_age()
print(age)

# Child Class
class Dog(Animal):

    def __init__(self, color, age, behaviour, type):
        super().__init__(color, age, behaviour, type)
    

    def dog_sound(self):
        print("Dog barks")


# Creating Child Object
d1 = Dog("Black", 5, "Friendly", "Pet")

print(s1.get_color())
print(s1.get_age())
print(s1.get_behaviour())
print(s1.get_type())


s1.dog_sound()

      

        