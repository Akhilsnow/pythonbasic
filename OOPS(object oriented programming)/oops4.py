


# > issubclass method(sub,sup)

class school:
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
object.func2()

print(issubclass(student1,school))
print(issubclass(student2,student3))

# >isinstance method(object,class)

class school:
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
object.func2()

print(isinstance(object,student3))
print(isinstance(object,student2))
