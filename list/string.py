"""str1='a'
str2='python'
print(type(str1))
print(type(str2))
str3='''i am akhil
i am from ernakulam'''
print(str3)
for i in str2:
    print(i)"""
# in operator
"""sen= 'python is simple'
print('i' in sen)"""

# len()
"""sen2='python is a language.'
print(len(sen))"""

# slicing
"""sen2='python is a language.'
print(sen2[1:10:2])
print(sen2[2])
print(sen2[2:15])"""

# .upper and .lower
"""sen2='python is a language'
senupper=sen2.upper()
print(senupper)

output
PYTHON IS A LANGUAGE

sen3='PYTHON IS A LANGUAGE'
senlower=sen3.lower()
print(senlower)

output
python is a language"""

# strip 
"""sen1='         ALL is   WELL             '
print(sen1.strip())
print(sen1)

output
ALL is   WELL
         ALL is   WELL"""

# split
"""sen3='PYTHON IS A LANGUAGE'
li=sen3.split()
li1=sen3.split('A')
print(li)
print('total words',len(li1))

output
['PYTHON', 'IS', 'A', 'LANGUAGE']
['PYTHON IS ', ' L', 'NGU', 'GE']
total words 4"""

# q.sen2='python is a simple programming language. python also follows object oriented programming paradigm'
# find P or p starting words in the question?

"""sen2='python is a simple programming language. python also follows object oriented programming paradigm'
li=sen2.split()
count=0
for i in li:
    if i[0]=='p'or i[0]=='P':
        count+=1
        print(i)
print(count)

output
python
programming
python
programming
paradigm
5"""

# STRING FORMATING

"""a=15
b=25
c=a+b
print('the sum of', a, 'and', b, 'is', c)

d='the sum of {} and {} is {}'
print(d.format(a,b,c))

e=f'the sum of {a} and {b} is {c}'
print(e)

output
the sum of 15 and 25 is 40
the sum of 15 and 25 is 40
the sum of 15 and 25 is 40"""



# isalnum
""""sen='asdfghjkl1234567890'
print(sen.isalnum())  """     

# isalpha
"""sen1='asdfghjkl1234567890'
print(sen1.isalpha())"""

# isdigit
"""sen2='asdfghjkl1234567890'
print(sen2.isdigit())"""

# isupper
"""sen3='ASDFGHJKL12345'
print(sen3.isupper())"""

# islower
"""sen4='asdffffffghjkl12345'
print(sen4.islower())"""

# title
"""sen2='python is a simple programming language. python also follows object oriented programming paradigm'
print(sen2.title())

output
Python Is A Simple Programming Language. Python Also Follows Object Oriented Programming Paradigm"""

# join
"""a=['python', 'is', 'a', 'simple', 'programming']
b=''
for i in  a:
    b+=i+' '                                                normal way
print(b)

output
python is a simple programming """
                
"""a=['python', 'is', 'a', 'simple', 'programming']
b=' '.join(a)                                                     build in method
print(b)

output
python is a simple programming"""

"""str1=input('enter a string')
rev=str1[::-1]

if str1==rev:
    print('palindrome')
else:
    print('nat a palindrome')"""
    
