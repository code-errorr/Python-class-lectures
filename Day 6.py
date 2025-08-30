# # wap to creat facbonacci series up to nth term

n=int(input('n='))
i,j=0,1
a=1
print(i,end='')
print(j,end='')
while(a<=(n-2)):
    k=i+j
    print(k,end="")
    i=j
    j=k
    a=a+1






## for loop 
'''

for i in range(10):
    print(i)



l=[10,29,34,56,35]
for i in l:
    print(i,end=',')


'''
## nested loop

#question 1
'''
n=int(input("enter term "))
i=1
while(i<=n):
    j=1
    while(j<=n):
        print(i,end="")
        j=j+1
    print()
    i=i+1
'''    


# question 2
'''
n=int(input("enter term "))
i=1
while(i<=n):
    j=1
    while(j<=i):
        print(i,end="")
        j=j+1
    print()
    i=i+1
'''

'''
n=int(input('enter term'))
i=n
while(i>=1):
    j=n
    while(j>=i):
        print(j,end="")
        j=j-1
    print()
    i=i-1
    '''
#star print even and odd row line question
'''
n=int(input('term no '))
i=1
while(i<=n):
    if(i%2==0):
        j=1
        while(j<=i):
            print( '*', end="")
            j=j+1
    else:
        j=1
        while(j<=i):
            print(j,end="")
            j=j+1
    print()
    i=i+1

'''
# odd rows place 
'''
n=int(input('term no '))
i=1
while(i<=n):
    if(i%2==0):
        j=1
        while(j<=i):
            print( j, end="")
            j=j+1
    else:
        j=1
        while(j<=i):
            print('*',end="")
            j=j+1
    print()
    i=i+1

'''

# star in coloumn line

#WAP for

'''n=int(input('enter value= ' ))
i=k=1
while(i<=n):
    j=1
    while(j<=i):
        print(k,end=" ")
        k=k+1
        j=j+1
    print()
    i=i+1
    '''

# wap
'''
n=int(input('enter value'))
i=n
while(i>=1):
    j=i
    while(j>=1):
        print(j,end= ',')
        j=j-1
    k=2
    while(k<=(n-1)+1):
        print(k,end=",")
        k=k+1
    print()
    i=i-1
    '''

##ELSE

'''
m=int(input())
i=1
while(i<=m):
    if(i==80):
        break
    print(i)
    i=i+1
else:
    print('else excecuted')
    '''
    
## for finding prime no or not


'''
n=int(input('enter value= '))
for i  in range(2,(n//2+1)):
      if(n%i==0):
          print(n,"is not p")
          break
else:
    print(n,'is prime')

'''
# REverse number
'''
n=(input('vaule'))
rn= n[::-1]
n=int(rn)
print('reverse no',rn)
'''


## to find no of constant and vowels

'''
n=input("enter a string: ")
v=c=0
l=['A','E','I','O','U','a','e','i','o','u']
for i in n:
   if i in l:
       v=v+1
   else:
       c=c+1
print('no of vowels:',v)
print('no of constant:',c)

'''

#wap to print all the prime no from 1 to 100
'''
for i in range (2,101):
    for j in range(2,(i//2+1)):
        if (i%j==0):
            break
    else:
        print(i)
'''

# wap to print armstrong number from 1 to 5000





   
   
























    



















































            

















































    
        
