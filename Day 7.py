 # Function
'''
def add():
    add function will add two number
    a=10
    b=20
    c=a+b
    print(c)
def div(a,b):#defination
    return(a//b)
print(add.__doc__)   # will print docstring of add function
add()                # calling of add function
print("sum",add())     
a=int(input("enter a="))
b=int(input("enter no ="))   
d=div(a,b)           #call of div fun
print("divion = ",d)
'''

##calling a function
'''
def abc():
    print("abc is called")
def xyz():
    abc()
    print("xyz is also clled")
  ''' 
'''
def x():
    print("x is called ")
def abc(a):
    a()
    print("abc is called")
a=x
abc(a)
'''
# scopes
'''
total=0 
def sum (a,b):
    total = a+b
    c=a+b
    print(c)
    print(total)
print(c)    #error
print(total)    
 '''
''' 
a=10
def abc():
    print(a)
def xyz(): 
    print(a)    
   
    '''
 # WAP to find factorial
    
'''    
def fact(n):
    if(n==1):
        return 1
    else:
        return n*fact(n-1)
print("factorial=",fact(5))     
'''
# wap to multiple using sum 
'''
def rsum(a,b):
    if(b==1):
        return a
    else:
        return a+rsum(a,b-1)
print("multipliction =",rsum(3,4))    
            
'''


# filter 
'''
def even (n):
    if(n%2==0):
        return n
a=[1,2,3,4,5,6]    
b=filter(even,a)
b=filter(even,b)
print(list(b))

'''    
    

   
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    