# 4.Shape Area Calculator Using Polymorphism
# Create a base class named Shape with a method area().
# Create child classes Circle, Rectangle, and Triangle.
# Requirements:
# • Circle should accept radius and calculate π × radius².
# • Rectangle should accept length and width and calculate length × width.
# • Triangle should accept base and height and calculate ½ × base × height.
# • Each child class must implement its own area() method.
# • Store different shape objects in a list and loop through the list to display each area.


import math

# Parent Class
class Shape:
    def area(self):
        pass


# Child Class 1
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


# Child Class 2
class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


# Child Class 3
class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height


# Creating Objects
c1 = Circle(5)
r1 = Rectangle(10, 5)
t1 = Triangle(8, 6)


# Storing Objects in List
shapes = [c1, r1, t1]


# Displaying Area
for shape in shapes:
    print("Area:", shape.area())



    