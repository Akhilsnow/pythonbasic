#for i in range(start,stop,step)

'''for i in range(10):
   print(i)

for i in range(1,11):
    print(i)

for i in range(1,10,2):
    print(i)'''

#print even numbers from 30 to 50

'''for i in range(30,50,2):
    print(i)'''

# print multiplation table of a number

'''num=int(input(' enter a number'))
for i in range(1,11):
    print(i,"*",num,"=",i*num)'''


#find factorial of a number


'''num=int(input('enter a number'))
fact=1
for i  in range(1,num+1):
    fact=fact*i
print(fact)'''

#find a sum of n  number?

'''num=int(input('enter a number'))
total=0
for i in range(1,num+1):
    total=total+i
    print(total)'''

#find the multiples of 3 and 5 from 10 to 50

'''for i in range(10,50):
  if i%5==0 and i%3==0:
   print(i)'''


# swapping(without introducting atother variable)
'''a=10
b=20
a,b=b,a
print('a=',a)
print('b=',b)'''

#swapping (using a temporary variable)

'''a=10
b=20
temp=a
a=b
b=temp
print(a)
print(b)'''



'''num=int(input('enter a number'))
for i in range(2,num):
    if num%i==0:
        print('the number is not a prime')
        break
else:
    print('the number is prime')'''


name='PYTHON'
for letter in name:
   print(letter)



for letter in 'AKHIL':
   print(letter)



