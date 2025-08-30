###loop or international
'''i=0 #step 1 initialization
while(i<10): #conditon
     print('nitin')# statement 
     i=i+2
     '''
# nested loop
'''
i=0
while(i<12):
    if(i==10):
        print('no')
    elif(i==2):
        print('oh yeh')
    else:
        print('YEs')
    i=i+1

'''
# indecrement
'''
i=1
while(i<=10):
    print(i,end="")
    i=i+1
    '''
# for decrement
'''
    
i=10
while(i>=1):
    print(i,end='')
    i=i-1
'''

## questions

# Factorial
'''
n=int(input('input value'))
i=1
while(n>=1):
    i=i*n
    n=n-1
print('factorial=',i)    
'''

#to find sum , no of digits and reverse
'''
n= int(input('Enter number'))
n2=n
rn=n1=s=0
while(n>0):
    rn=rn*10+n%10
    n1=n1+1
    s=s+n%10
    n=n//10
print('Sum',s)
print('NO of digits',n1)
print('Reverse',rn)
if(n2==rn):
    print(n2,'is palindrom')
else:
    print(n2,'is not palindrom')'''



# for reverse number
'''rn=int(input('value'))
i=0
while(i>0):
    i=i*10+rn%10
    rn=rn//10
print(i)
'''

#break
'''
i=1
while(i<=10):
    if(i==5):
        break
    i=i+1
    print(i,end="")
    
    
'''
# continue
'''
i=0
while(i<15):
    i=i+1
    if(i>5 and i<10):
        continue
    print(i)'''


# pass
'''
i=1
while(i>=4):
    i=1+2
    pass
print('i = chutiya')

'''

# WAP to check prime or not

'''
n= int(input("Enter no = "))
i=2
reminder=0
while(i<=n//2):
    if(n%i==0):
        reminder = 1
    i=i+1
if(reminder==0):
    print("is prime no ",n )
else:
    print('iis not prime no',n)
    '''



## Amstrong NO:
'''
n=input('n:')
l= len(n)
n1=int(n)
s=0
while(n1>0):
    r=n1%10
    s=s+r**l
    n1=n1//10
if(s==int(n)):
    print(n,'is Amstrong no')
else:
    print (n,'is not amstrong no ')    


'''









































































