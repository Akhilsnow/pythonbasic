'''tup=(1,'helow')
print(type(tup))

tup1=1,2,
print(type(tup1))

tup2=1
print(type(tup2))
print(tup2)

print(tup[-1])
print(len(tup))'''

# reassiging value is not possible in tuple
'''tup1=(2,3,4)
tup1[1]=12                'tuple' object does not support item assignment
print(tup1)'''


# HOW TO CHANGE ?
# 1. convert tuple to a list
'''tup1=(2,3,4)
list1=list(tup1)'''
# 2. complete the procss
'''list1[1]=12'''
# 3.convert back to tuple
'''tup1=tuple(list1)
print(tup1)
'''


'''n = int(input('Enter the limit: '))
even = []
for i in range(1, n + 1):
    if i % 2 == 0:
        even.append(i)
print(even)
even.insert(2,1000)
print(even)'''

# PACKING
'''tup1=(2,3,4)
print(tup1)

output-(2, 3, 4)'''

# UNPACKING IN TUPLE
'''a,b,c=tup1
print(a,b,c,)
print(a)
print(b)
print(c)

output
2 3 4
2
3
4'''

'''tup1=(2,3,4,5,6,7,8,9)
a,*b,c=tup1
print(a)
print(b)
print(c)

output

2
[3, 4, 5, 6, 7, 8]
9'''

'''tup1=(2,3,4,5,6,7,8,9)
print(sum(tup1))
print(max(tup1))
print(min(tup1))

output
44
9
2'''
