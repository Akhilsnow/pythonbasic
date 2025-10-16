
'''n=int(input('enter the limit'))
for i in range(n):
    for j in range(n):
        if j==0 or i==0 and j!=0 and j!=n-1 or i==n//2 and j!=0 and j!=n-1 or i==n-1 and j!=n-1 or j==n-1 and i!=0 and i!=n//2:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()'''







'''for i in range(5):
  for j in range(5):             
     print(i,j)'''

'''output
0 0
0 1
0 2
0 3
0 4
1 0
1 1
1 2
1 3
1 4
2 0
2 1
2 2
2 3
2 4
3 0
3 1
3 2
3 3
3 4
4 0
4 1
4 2
4 3
4 4'''

'''for i in range(5):
  for j in range(5):             
     print(i,j,end=' ')


output
0 0 0 1 0 2 0 3 0 4 1 0 1 1 1 2 1 3 1 4 2 0 2 1 2 2 2 3 2 4 3 0 3 1 3 2 3 3 3 4 4 0 4 1 4 2 4 3 4 4 

'''


''' for i in range(5):
  for j in range(5):             
     print(i,j,end=' ')
  print()

output
0 0 0 1 0 2 0 3 0 4 
1 0 1 1 1 2 1 3 1 4 
2 0 2 1 2 2 2 3 2 4 
3 0 3 1 3 2 3 3 3 4 
4 0 4 1 4 2 4 3 4 4 '''



'''for i in range(5):
    for j in range(5):
        print("*",end='  ')
    print()



output
*  *  *  *  *  
*  *  *  *  *
*  *  *  *  *  
*  *  *  *  *  
*  *  *  *  *  '''





'''for i in range(5):
    for j in range(5):
        if j == 0 or j == 4 or i == 0 or i == 4:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

output
* * * * * 
*       * 
*       * 
*       * 
* * * * * '''

'''n=int(input('enter the limit'))#8
for i in range(n):
    for j in range(n):
        if j==n//2 or i==n//2:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()

output
        *      
        *       
        *       
        *       
* * * * * * * * 
        *       
        *       
        *    '''

'''n=int(input('enter the limit'))
for r in range(n):
    for c in range(n):
        if c==0 or r==0 or c==n-1 or r==n//2:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()


output

* * * * * * * * * 
*               * 
*               * 
*               * 
* * * * * * * * * 
*               * 
*               * 
*               * 
*               * '''


'''n=int(input('enter the limit'))
for i in range(n):
    for j in range(n):
        if (j==0 and i!=0)or (i==0 and j!=0 and j!=n-1)or (j==n-1 and i!=0)or i==n//2:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()

output

  * * *   
*       * 
* * * * * 
*       * 
*       * '''



'''n=int(input('enter the limit'))
for i in range(n): #rows
    for j in range(n-i):
        print('*',end=' ')
    else:   
        print(' ',end=' ')
    print()

output
* * * * *   
* * * *   
* * *   
* *   
*'''   



'''n=int(input('enter the limit'))
for i in range(n): #rows
    for j in range(i): #space
        print(' ',end=' ')
    for k in range(n-i): #stars
        print('*',end=' ')
    print()


output
* * * * 
  * * * 
    * * 
      * '''


'''n=int(input('enter the limit'))
for i in range(n): 
    for j in range(n-i): 
        print(' ',end=' ')
    for k in range(i+1):
        print('*',end=' ')
    print()


output
        * 
      * * 
    * * * 
  * * * *'''

 
'''n=int(input('enter the limit'))
for i in range(n): 
    for j in range(n-i): 
        print(' ',end=' ')
    for k in range(2*i+1):
        print('*',end=' ')
    print()'''


'''output
          * 
        * * * 
      * * * * * 
    * * * * * * * 
  * * * * * * * * *''' 


'''n=int(input('enter the limit'))
for i in range(n): 
    for j in range(i): 
        print('*',end=' ')
    print()
for i in range(n): 
    for j in range(n-i): 
        print('*',end=' ')
    print()

output

* 
* * 
* * * 
* * * * 
* * * * * 
* * * * 
* * * 
* * 
* 
'''

'''n=int(input('enter the limit'))
for i in range(n): 
    for j in range(n-i): 
        print(' ',end='')
    for k in range(i+1):
        print('*',end='')
    print()
for i in range(1,n):
    for j in range(i+1):
        print(' ',end='')
    for k in range(n-i):
        print('*',end='')
    print()

output
          * 
        * * 
      * * * 
    * * * * 
  * * * * * 
    * * * * 
      * * * 
        * * 
          * '''




n=int(input('enter the limit'))
for i in range(1,n):
    for j in range(i):
        print(' ',end=' ')                                   
    for k in range(2*n-2*i-1):
        print('*',end=' ')
    print()
for i in range(n):
    for j in range(n-i):
        print(' ', end=' ')
    for k in range(2*i-1):
        print('*',end=' ')
    print()
    
n=int(input('enter the limit'))   
for i in range(1,n+1):
    for j in range(n-i):
        print(' ', end=' ')
    for k in range(2*i-1):
        print('*',end=' ')
    print()
for i in range(n-1,0,-1):
    for j in range(n-i):
        print(' ', end=' ')
    for k in range(2*i-1):
        print('*',end=' ')
    print()