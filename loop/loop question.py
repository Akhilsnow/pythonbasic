'''1.Display the Square of Numbers from 1 to 10
2.print numbers from 20 to 1 using for loop
3.Find the Sum of Even Numbers from 1 to 100
4.Print the First 10 Fibonacci Numbers'''

#Q1.

for i in range(1,11):
    square=i**2
    print(square)


#Q2

for i in range(21,0,-1):
    print(i)


#Q3

sum=0
for num1 in range(2,101):
    if num1%2==0:
        sum=sum+num1
print(sum)
    
#Q3

a=0
b=1
for fib in range(1,11):
    print(a)
    sum=a+b
    a=b
    b=sum
