'''
def addnum():
    a=10
    b=12
    c=a+b
    print(c)
addnum()

def greet():
    print('hello world')

greet()'''
# arguement passing
'''def greet(a):
    print('hello '+a)
greet('AKHIL')
greet('JOSEPH')
greet('N G')'''


# OUTOUT
# 22
# hello world
# hello AKHIL
# hello JOSEPH
# hello N G


# POSITIONAL ARGUMENTS

'''def addnum(c,d):
    sum=(c+d)
    print(sum)
a=int(input('a=   :'))
b=int(input('b=   :'))
addnum(a,b)
addnum(20,5)
addnum(9,9)'''

# output
# a=   :5
# b=   :5
# 10
# 25
# 18

# function with three aruguments

'''def addnum(c,d,e):
    sum=(c+d+e)
    print(sum)
a=int(input('a=   :'))
b=int(input('b=   :'))
c=int(input('c=   :'))
addnum(a,b,c)
addnum(20,5,5)
addnum(9,9,9)'''

# output

# a=   :5
# b=   :5
# c=   :5
# 15
# 30
# 27

"""def check(number):
    if number%2==0:
        print("EVEN")
    else:
        print("ODD")
number=int(input('enter a number'))
check(number)"""

'''def multi(number):
    for i in range(1,11):
        num1=number2*i
        print(number2,'X',i,'=',num1)
number2=int(input('enter a number'))
multi(number2)'''

# output
# enter a number5
# 5 X 1 = 5
# 5 X 2 = 10
# 5 X 3 = 15
# 5 X 4 = 20
# 5 X 5 = 25
# 5 X 6 = 30
# 5 X 7 = 35
# 5 X 8 = 40
# 5 X 9 = 45
# 5 X 10 = 50

# DEFAULT ARGUMENT

'''def addnum(a=10,b=15,c=20):
    sum=a+b
    sum1=b+c
    print(sum)
    print(sum1)
    print('_____')

addnum()
addnum(5)
addnum(5,10)
addnum(5,10,15)'''

# output
# 25
# 35
# _____
# 20
# 35
# _____
# 15
# 30
# _____
# 15
# 25
# _____


# RETURN

'''def addnum(a,b):
    return a+b
print(addnum(2,3))
print('hello')'''

# output
# 5
# hello
 

'''def addnum(*limit):
    result=0
    for i in limit:
        result+=1
    print(result)

addnum(1,2)
addnum(1,2,3,4)
addnum(1,2,3,4,5,6,7,8,9)'''


'''def evennumbers(*numbers):
    num1=0
    for num1 in numbers:
        if num1%2==0:
            num1+=1
    print(num1)

evennumbers(1,2)
evennumbers(1,2,4)
evennumbers(1,2,3,4,5)'''

# RETURN

'''def addnum(a,b):
    return a+b
print(addnum(2,4))
print('hello')'''

# output
# 6
# hello

# RECURSIVE FUNCTION

'''def recursive(n):
    if n<=1:
        return n
    else:
        return n+recursive(n-1)
s=recursive(5)
print(s)'''

# output 15

'''def factorial(x):
    if x==1:
        return 1
    else:
        return(x*factorial(x-1))
print(factorial(5))'''

#output  120

# PASSING A LIST AS AN ARGUMENT
'''def my_function(food):
    for i in food:
        print(i)
fruits=['apple','banana','cherry']
my_function(fruits)'''

# output
# apple
# banana
# cherry

# LAMBDA(THE ANONYMOUS FUNCTION)

'''sum=lambda a,b,c:a+b+c
print('value of total:',sum(10,20,30))
print('value of total:',sum(100,200,300))'''

# output
# value of total: 60
# value of total: 600

# LOCAL 
'''def sum(a,b):
    total=a+b
    print('inside the function local',total)
    return total
sum(10,20)
# print(total)'''

# GLOBAL
'''total=10
def sum(a,b):
    total=a+b
    print(total)
    return total
sum(10,20)
print('outside the function global',total)'''

# MAP




# FILTERS
'''letters =['a','b','c','e','i','g','o','u']

def filter_vowels(letter):
    vowels = ['a','e','i','o','u']
    if letter in vowels:
        return True
    else:
        return False
filtered_vowels = filter(filter_vowels,letters)
vowels=tuple(filtered_vowels)
print(vowels)'''


# REDUCE




'''from functools import reduce


def do_sum(x1,x2):
    return x1+x2
total= reduce(do_sum,[1,2,3,4])
print(total)'''



# #Q1
# word=('hello','python','modules')
# up_word =list(map(str.upper,word))
# print(up_word)

# #Q2
# word=('hello','python','modules')
# length =list(map(len,word))
# print(length)


# #Q3
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# def even(n):
#     if n % 2 == 0:
#         return True
#     else:
#         return False
# even_numbers =filter(even, numbers)
# evennumber=list(even_numbers)
# print(evennumber)


# #Q4
# lists = ['python','sun','phone','ok']
# def word(n):
#     if len(n)>=4:
#         return True
#     else:
#         return False
# length =filter(word,lists)
# length_word=list(length)
# print(length_word)

import marksheet

mark=[]
for i in range(5):
    m=int(input(f"enter mark {i+1}:"))
    mark.append(m)

percentage=marksheet.calculate_percentage(mark)  
grade=marksheet.grade(percentage)     

print('percentage:',percentage)
print('grade:',grade)
                