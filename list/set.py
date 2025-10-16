"""fruit={"apple","banana","orange","mango"}
print(fruit)

output
{'orange', 'mango', 'banana', 'apple'}"""

"""fruit={"apple","banana","orange","mango",True,1,False,0}
print(fruit)
print(len(fruit))

output
{False, True, 'orange', 'mango', 'banana', 'apple'}
6"""

"""set1=set()
print(type(set1))

output
<class 'set'>"""

"""fruit={"apple","banana","orange","mango"}
for i in fruit:
    print(i)

output

apple
banana
orange
mango
"""

# set constructor
"""set1={"apple","banana","orange","mango"}
set2=set()
set3={}
print(type(set2))
print(type(set2))

output
<class 'set'>
<class 'set'>"""

#  ADD A VALUE TO THE SET
"""set1={"apple","banana","orange","mango"}
set1.add('python')
print(set1)"""

# UPDATE ()USES TO ADD A ITERABLE(LIST,TUPLE,SET,ETC)
"""set2={'tomato','onion','chilly'}
set1.update(set2)
print(set1)

OUTPUT
{'orange', 'apple', 'banana', 'mango', 'python'}
{'orange', 'onion', 'apple', 'banana', 'mango', 'python', 'chilly', 'tomato'}"""


# UNION

"""set1={"apple","banana","orange","mango"}
set2={'tomato','onion','chilly'}
set3=set1.union(set2)
print(set3)

output

{'mango', 'apple', 'tomato', 'chilly', 'orange', 'onion', 'banana'}"""


# INTERSECTION
"""set1={"apple","banana","orange","mango","mellon"}
set2={'tomato','onion','chilly','apple','mellon'}
set3=set1.intersection(set2)
print(set3)
set1.intersection_update(set2)
print(set1)

output

{'mellon', 'apple'}
{'mellon', 'apple'}"""

# DIFFERENCE

"""set1={"apple","banana","orange","mango","mellon"}
set2={'tomato','onion','chilly','apple','mellon'}
set3=set1.difference(set2)
print(set3)
set3=set2.difference(set1)
print(set3)

output

{'banana', 'mango', 'orange'}
{'onion', 'tomato', 'chilly'}"""

# REMOVE

"""set1={"apple","banana","orange","mango","mellon"}
set1.remove('banana')
print(set1)

output
{'mellon', 'apple', 'mango', 'orange'}"""

# pop - remove a random element, each time
"""set1={"apple","banana","orange","mango","mellon"}
set1.pop()
print(set1)

output
{'banana', 'apple', 'mango', 'orange'}""" 

