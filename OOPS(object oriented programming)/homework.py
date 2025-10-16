
"""question 1

Student Grades
Create a class Student with attributes name and marks (list of 3 marks).
Method: average() → calculates average marks
Method: grade() → returns grade
≥ 90 → A, ≥ 75 → B, ≥ 50 → C, <50 → F

question 2

Calculator Class
Create a class Calc with attributes:
num1 → first number
num2 → second number
Methods:
add() → returns the sum of num1 and num2
sub() → returns the difference of num1 and num2
mul() → returns the product of num1 and num2
divi() → returns the division of num1 by num2

question 3

Multi level inheritance PROBLEM
Create three classes:
School (Grandparent)
Attribute: school_name
Method: display_school() → prints the school name
Teacher (Parent, inherits from School)
Attribute: teacher_name
Method: display_teacher() → prints the teacher’s name
Student (Child, inherits from Teacher)
Attribute: student_name
Method: display_student() → prints the student’s name
Task:
Create a Student object.
Call all methods to display school, teacher, and student details.

question 4

Multiple Inheritance Example
Create three classes:
Person (Parent 1)
Attributes: name and age
Method: display_person() → prints name and age
Job (Parent 2)
Attributes: company and position
Method: display_job() → prints company and position
WorkingStudent (Child, inherits from both Person and Job)
Attribute: student_id
Method: display_student_id() → prints student ID
Task:
Create a WorkingStudent object.
Call all methods to display personal details, job details, and student ID."""


# question1

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks 

    def average(self):
        return sum(self.marks) / len(self.marks)

    def grade(self):
        avg = self.average()
        if avg >= 90:
            return "A"
        elif avg >= 75:
            return "B"
        elif avg >= 50:
            return "C"
        else:
            return "Fail"


s1 = Student("Akhil", [85, 90, 78])
print("Name:", s1.name)
print("Marks:", s1.marks)
print("Average:", s1.average())
print("Grade:", s1.grade())


# question2

class Calc:
    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2

    def addition(self):
        print(f"Addition:{self.num1 + self.num2}")

    def subtraction(self):
        print(f"Subtraction:{ self.num1 - self.num2}")

    def multiplication(self):
        print(f"Multiplication:{self.num1 * self.num2}")

    def division(self):
       print(f"Division:{(self.num1+self.num2)/2}")
        
c= Calc(10, 5)
c.addition()
c.subtraction()
c.multiplication()
c.division()

# question3

class grandparent:
    def display_school(self):
        print(f"school name: school")

class parent(grandparent):
    def display_teacher(self):
        print(f"teacher name: miss")

class child(parent):
    def display_student(self):
        print(f"student name: akhil")

c=child()
c.display_school()
c.display_teacher()
c.display_student()


# question4
