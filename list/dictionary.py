"""dic1={'name':'akhil','place':'ernakulam'}
print(type(dic1))
print(dic1)

dic1={'name':'akhil','place':'ernakulam','name':'joseph'}
print(dic1)"""
#  accessing value in distionary

"""print(dic1['place'])"""

# adding new key with value 

"""dic1['qualification']='degree'
print(dic1)"""

# updating the value of existing key

"""dic1['place']='petta'
print(dic1)"""

# output
# <class 'dict'>
# {'name': 'akhil', 'place': 'ernakulam'}
# {'name': 'joseph', 'place': 'ernakulam'}
# ernakulam
# {'name': 'joseph', 'place': 'ernakulam', 'qualification': 'degree'}
# {'name': 'joseph', 'place': 'petta', 'qualification': 'degree'}

# num1={}
# for i in range(1,11):
#     num1[i]=i*i
# print(num1)

# # update to add multiple values

# num1.update({11:121,12:144})
# print(num1)

# #  removing an element

# num1.pop(10)
# print(num1)

# #  remove last element

# num1.popitem()
# print(num1)

# # delete

# del num1[6]
# print(num1)
# output - {1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 6: 36, 7: 49, 8: 64, 9: 81, 10: 100}
# output - {1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 6: 36, 7: 49, 8: 64, 9: 81, 10: 100, 11: 121, 12: 144}
# output - {1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 6: 36, 7: 49, 8: 64, 9: 81, 11: 121, 12: 144}
# output - {1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 6: 36, 7: 49, 8: 64, 9: 81, 11: 121}
# output - {1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 7: 49, 8: 64, 9: 81, 11: 121}


"""str1='python is a simple and interpreted programming language'
dict1={}
list1=[]
temp=str1.split()
for i in temp:
    if i[0] not in dict1:
        dict1[i[0]]=[]
        dict1[i[0]].append(i)
    else:
        if i not in dict1[i[0]]:
            dict1[i[0]].append(i)
print(dict1)"""

# dic1={'name':'akhil','place':'ernakulam','name':'joseph'}
# print(dic1.keys())
# # dict_keys(['name', 'place'])
# print(dic1.values())
# # dict_values(['joseph', 'ernakulam'])
# print(dic1.items())
# # dict_items([('name', 'joseph'), ('place', 'ernakulam')])

# dict2={'class':{'student':{'name': 'akhil','mark':{'maths': '50','physics':'20'}}}}
# print(dict2['class']['student']['mark']['physics'])
