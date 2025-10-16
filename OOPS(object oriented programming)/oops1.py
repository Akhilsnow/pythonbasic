# how to create a class (create an object named p1 and print the value of x:)

"""class MyClass:
    x=5
p1 = MyClass()
print(p1.x)"""

# Calling method and attributes

class Car:
    brand='BMW'
    color='BLACK'
    def drive(self): 
        # self is required
        print('car is driving')

"""print(Car.brand)
print(Car.drive())"""

my_car=Car()
print(my_car.brand)
print(my_car.color)
my_car.drive()
