# <!-- Q4. Inheritance – Vehicle Management

# 3 classes banao:
# - Vehicle (Parent class)
# - Car (Child class)
# - Bike (Child class)
# Requirements:
# - Vehicle mein brand aur speed rakho.
# - Car mein fuel_type add karo.
# - Bike mein mileage add karo.
# - Har class ka apna display() method hona chahiye. -->


class Vehicle:
    def __init__(self,brand,speed):
        self.brand=brand
        self.speed=speed
    def show(self):
        print("Brand",self.brand)
        print("Speed",self.speed)
class car(Vehicle):
    def __init__(self, brand, speed,fuel_type):
         super().__init__(brand, speed)
         self.fuel_type=fuel_type
    def show(self):
        super().show()
        print("Fuel Type",self.fuel_type)

class Bike(Vehicle):
     def __init__(self, brand, speed,mileage):
          super().__init__(brand, speed)
          self.mileage = mileage
     def show(self):
        super().show()
        print("mileage",self.mileage)


c1 = car("toyoto",180,"Petrol")
# print(c1.brand,c1.speed,c1.fuel_type)

b1 = Bike("Honda",100,45)
c1.show()
print("==============================")
b1.show()