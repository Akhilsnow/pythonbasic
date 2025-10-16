'''try:
    numerator=10
    denominator=0
    result=numerator/denominator
    print(result)
except:
    print('error:denominator cannot be zero')'''
# output  error:denominator cannot be zero


'''try:

    even_numbers=[2,4,6,8]
    print(even_numbers[2])
    a=5/0
    print(a)
except ZeroDivisionError:
    print('denominator cannot be 0')
except IndexError:
    print('index out of bound')'''
 

#  python try with else clause

'''try:
    num=int(input('enter a number'))
    assert num%2==0
except:
    print('not an even number')
else:
    reciprocal=1/num
    print(reciprocal)'''
    

# raising an exception

x=10
if x>5:
    raise Exception('x should not exceed 5. the value of x was:{}'.format(x))

# output  Exception: x should not exceed 5. the value of x was:10 n