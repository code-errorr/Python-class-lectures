#functions
"""
def average(a,b,c,d,e):
    avg = (a+b+c+d+e)/5
    return avg

h=int(input("Enter no  "))
b=int(input("Enter no  "))
c=int(input("Enter no  "))
d=int(input("Enter no  "))
e=int(input("Enter no  "))

n=average(h,b,c,d,e)
print(n)
    """
    
#Recursion
def factorial(n):
    if n==1 or n==0:
        print(n)
        fact=n*(n-1)
        return fact
    
        
         