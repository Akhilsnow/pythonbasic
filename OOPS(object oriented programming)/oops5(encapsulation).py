              # PUBLIC 

'''class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks     

student1=student("akhil",90)
print(student1.marks)
# in PUBLIC any body can access/modify directly 
student1.marks=200
print(student1.marks)'''

# output
# 90
# 200

             # PROTECTED

'''class student:
    def __init__(self,name,marks):
        self.name=name
        self._marks=marks     

student1=student("akhil",90)
print(student1.marks)
# if we see this _ in a code we have to know that is protected. we can change like in public,but we dont do that
student1.marks=200
print(student1.marks)'''


            #   PRIVATE

'''class student:
    def __init__(self,name,marks):
        self.name=name
        self.__marks=marks     

student1=student("akhil",90)
print(student1.marks)
# in PRIVATE we cannot modify or access from outside
student1.marks=200
print(student1.marks)'''

# output
# error if we modify/acess



# GETER SETER METHOD

class student:
    def __init__(self,name,marks):
        self.__name=name
        self.__marks=marks
    
    def set_marks(self,marks):
        if 0 <=marks <=100:
            self.__marks=marks
        else:
            print("invalid mark")

    def get_marks(self):
        return self.__marks
    
s1=student('akhil',90)
s1.set_marks(80)
print(s1.get_marks())

s1.__mark=1111
print(s1.get_marks())