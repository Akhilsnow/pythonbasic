# if else
# Q. CHECK GIVEN NUMBER IS ODD

'''a=int(input('enter a number'))
if a%2==1:
    print('odd')
else:
    print('even')'''





#q.enter the age of a student and check weather eligible for voting

'''age=int(input('enter a number'))
if age>=18:
    print('eligible')
else:
    print('not eligible')'''
        
    
            
'''a=int(input('enter a number'))
b=int(input('enter a number'))
if a>b:
    print('a is greater than b')       #ans=b is greater than a
else:
    print('b is greater than a')'''



'''a=int(input('enter a number'))
b=int(input('enter a number'))        #ans=12  is greater than  10
if a>b:
    print(a,' is greater than ',b)
else:
    print(b,' is greater than ',a)'''



# if elif

'''num1=int(input('enter a number'))
num2=int(input('enter a number'))        
if num1>num2:
    print(num1,' is greater than ',num2)   
elif num2>num1:
    print(num2, ' is greater than ',num1)
else:
    print('number are equal') '''                 


#q.PREDICT THE MARK OF A STUDENT ACCORDING TO THE AVERAGE MARK AS PER THE CONDITIONS
'''M>=90 A+
M>=80  M<89  A
M>=70  M<79 B+
M>=60  M<69 B
FAIL'''


'''mark=int(input('average mark'))
if mark>=90:
    print('a+')
elif mark>=80 and mark<89:
    print('a')
elif mark>=70 and mark<79:
    print('b')
elif mark>=60 and mark<69:
    print('c')
else:
    print('fail')'''




'''mark1=int(input('average mark'))
mark2=int(input('average mark'))
mark3=int(input('average mark'))
mark=mark1+mark2+mark3
mark=mark/3
print(mark)
if mark>=90:
    print('a+')
elif mark>=80 and mark<89:
    print('a')
elif mark>=70 and mark<79:
    print('b')
elif mark>=60 and mark<69:
    print('c')
else:
    print('fail')'''


'''num1=int(input('number1'))
num2=int(input('number2'))
print('1.ADDITION')
print('2.SUBSTRACTION')
print('3.MULTIPLICATION')
print('4.AVERAGE OF NUMBERS')
choice=int(input('enter your choice'))
if choice==1:
    print(num1+num2)
elif choice==2:
    print(num1-num2)
elif choice==3:
    print(num1*num2)
elif choice==4:
    print((num1+num2)/2)
else:
    print('INVALID OPTION')'''


#VIBGYOR

'''color=input('enter color code')
if color=='v' or color=='V':
    print('violet')
elif color=='i' or color=='I':
    print('indigo')
elif color=='b' or color=='B':
    print('blue')
elif color=='g' or color=='G':
    print('green')
elif color=='y' or color=='Y':
    print('yellow')
elif color=='o' or color=='O':
    print('orange')
elif color=='r' or color=='R':
    print('red')
else:
    print('INVALID COLOR')'''



#electricity bill

'''ebill=int(input('enter the unit used'))
if ebill>=0 and ebill<101:
    charges=ebill*.5
elif ebill>=101 and ebill<200:
      charges=50+(ebill-100)
elif ebill>=201 and ebill<300:
      charges=150+(ebill-200)*1.5
elif ebill>300:
      charges=300+(ebill-300)*2
print('electricty bill is' ,charges)'''


''' net salary = bs+hra+ta+pf
bs<=10000
hra=5%
ta=3%
pf=2%

bs 10k-20k
hra=4%
ta=3%
pf=4%

bs 20k- 50k
hra=6%
ta=4%
pf=4%'''


basic_salary=int(input('enter your basic salary'))
if basic_salary<=10000:
   hra=basic_salary*0.05
   ta=basic_salary*0.03
   pf=basic_salary*0.02
elif basic_salary>=10000 and basic_salary<=20000:
     hra=basic_salary*0.04
     ta=basic_salary*0.03
     pf=basic_salary*0.04
elif basic_salary>=20000 and basic_salary<=50000:
     hra=basic_salary*0.06
     ta=basic_salary*0.04
     pf=basic_salary*0.04
print('net salary is' ,basic_salary+hra+ta+pf)



