# INHERITANCE


# 1.single inherittance

'''class parent:
    def greet(self):
        print('hello from parent')

class child(parent):
    def greet_child(self):
        print('hello from child')

c=child()
c.greet()
c.greet_child()'''

# OUTPUT
# hello from parent
# hello from child


# 2. multi-level inherittance

'''class grandparent:
    def greet_grandparent(self):
        print("hello from grandparent")

class parent(grandparent):
    def greet_parent(self):
        print("hello from parent")

class child(parent):
    def greet_child(self):
        print("hello from child")

c=child()
c.greet_grandparent()
c.greet_parent()
c.greet_child()'''

# output
# hello from grandparent
# hello from parent
# hello from child


# 3.   multiple inheritance 

'''class calculation1:
    def summation(self,a,b):
        return a+b;
class calculation2:
    def multiplication(self,a,b):
        return a*b;
class calculation3(calculation1,calculation2):
    def Divide(self,a,b):
        return a/b;

d=calculation3()
print(d.summation(10,20))
print(d.multiplication(10,20))
print(d.Divide(10,20))'''

# OUTPUT
# 30
# 200
# 0.5


# 4.   Hierarchical Inheritance

'''class parent:
    def func1(self):
        print("this function is in parent class.")

class child1(parent):
    def func2(self):
        print("this function is in child 1.")
    
class child2(parent):
    def func3(self):
        print("this function is in child 2.")

object1=child1()
object2=child2()
object1.func1()
object1.func2()
object2.func1()
object2.func3()'''


# OUTPUT
# this function is in parent class.
# this function is in child 1.
# this function is in parent class.
# this function is in child 2.


# 5. Hybrid Inheritance

'''class school:
    def func1(self):
        print("this function is in school")

class student1(school):
    def func2(self):
        print("this function is in student1")

class student2(school):
    def func3(self):
        print("this function is in student2")

class student3(student1,school):
    def func4(self):
        print("this function is in student3")

object=student3()
object.func1()
object.func2()'''
