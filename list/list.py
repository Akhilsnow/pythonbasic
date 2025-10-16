'''li=['akhil_joseph',27,6.3,0.5,'ernakulam']
print(li)'''
#data type of a list
'''print(type(li))'''
# ACCESS A VALUE FROM A LIST
'''print(li[3])
print(li[1])'''
# reassigning value to a specefic index
'''li[0]='kochi'
print(li)'''
# delete an element from the list
'''del li[2]
print(li)'''
# to delete the data structure
'''li.clear()
print(li)'''
# length 
'''print(len(li))'''


# list concatination
'''li1=['hello',123,'python']
li2=li+li1
print(li2)'''
# repetation of elements
'''print(li*2)'''

# MEMBERSHIP OPERATOR(in,not in)

'''print(12 in li)
print(12 not in li)'''

# Looping through a list
'''for i in  li:
    print(i)
lis=[12,3,4,5,6,7,8,9,0]
print(lis[2])
print(lis[-2])
print(lis[-5])
print(lis[-6])'''

# looping through a list using while loop
'''lis=[12,3,4,5,6,7,8,9,0]
length=len(lis)
print(length)
i=0
while i<length:
    print(lis[i])
    i+=1'''

# sliceing

# list_name[start:stop:step]
'''lis=[12,3,4,5,6,7,8,9,0]
print(lis[3:6])                   [5, 6, 7]
print(lis[3:8:2])                 [5, 7, 9]
print(lis[:8:2])                  [12, 4, 6, 8]
print(lis[::2])                   [12, 4, 6, 8, 0]
print(lis[::-1])                  reverse the list [0, 9, 8, 7, 6, 5, 4, 3, 12]

lis=[12,3,4,5,7,6,8,9]
print(lis[-3:-7:-1])               [6, 7, 5, 4]'''

# adding new value at the end of the list

'''li2=[6,7,8,9]
                                [6, 7, 8, 9, 12]'''


# add [11,13,23,1] to oddlist and [24,34,56,78,2] to evenlist

'''li=[11,13,23,24,34,56,78,2,1]
odd=[]
even=[]
for i in li:
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
print(odd)
print(even)'''

# COUNT (Repetation of an element)
'''li=[11,13,23,24,1,34,1,56,1,78,2,1]
print(li.count(1))'''

# REMOVE(with element)
'''li=[11,13,23,24,1,34,1,56,1,78,2,1]
li.remove(1)
print(li)'''

# pop(with index number)
'''li=[11,13,23,24,1,34,1,56,1,78,2,1]
li.pop(1)
print(li)'''

# inset( to add a  number in a specific point)(index,element)
'''li=[11,13,23,24,1,34,1,56,1,78,2,1]
li.insert(1,100)
print(li)'''

# nexted 
'''li=[11,13,[23,24,[1,34],1,56],1,78,2,1]
print(li[2]) 
print(li[2][2])
print(li[2][2][1])
answer
[23, 24, [1, 34], 1, 56]
[1, 34]
34'''

