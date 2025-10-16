                    #   CONSTRUCTOR [     __init__()   ]


"""class myClass:

    def __init__(self):
        print('inside the class myClass')
    def hello(self):
        print('hello')
c=myClass()   
"""

class person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def greet(self):
        print(f"Hello, i am {self.name} and i am {self.age} years old")

p1=person('AKHIL',27)
print(p1.name)
print(p1.age)

p1.greet()

p2=person('JOSEPH',27)
print(p2.name)
print(p2.age)

p2.greet()

#OUTPUT

# # AKHIL
# 27
# Hello, i am AKHIL and i am 27 years old
# JOSEPH
# 27
# Hello, i am JOSEPH and i am 27 years old 


import math
class circle:
    def __init__(self,radius):
        self.radius=radius
    def area(self):
        print(f"area is {math.pi*self.radius**2}")
    def circumference(self):
        print(f"circumference is {math.pi*2*self.radius}")
c=circle(5)
c.area()
c.circumference()

# OUTPUT
# area is 78.53981633974483
# circumference is 31.41592653589793

