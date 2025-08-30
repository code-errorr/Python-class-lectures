'''a=5*2/2
print(a)
5.0
5>2 and 4<3
False
2>5 and 4>2
False
10>3 and 5<10
True
2**5**1
32
2**3**2
512

# Swaping of two number
a=int(input('enter a:'))
b=int(input('enter b:'))
a=a+b
b=a-b
a=a-b
print('a=',a)
print('b=',b)

# for python only
a=input('enter value a')
b=input('enter value b')
a,b=b,a
print('a=',a)
print('b=',b)
#simple interset

P=int(input('Enter value of P '))
R=int(input('Enter value of R '))
T=int(input('Enter value of T '))
SI = (P*R*T)/100
print('SI=',SI)


# area of circle

r=float(input('Radius'))
P=3.14
area= P*r*r
print('area = ',area)

# Area of triangle

Base = float(input('Base = '))
Height= float(input('Height = '))
Area=0.5*Height*Base
print('Area = ',Area)             

# area of rectangle

Length=float(input('L = '))
width=float(input('B = '))
area=Length*width
print('area = ',area)

#avg of 3 no

a=float(input('value'))
b=float(input('value'))
c=float(input('value'))
Avg=(a+b+c)/3
print('Avg',Avg)


n=int(input('Enter value'))
total=0
for i in range(n):
    number = float(input('values'))
    total+=number
average= total/n
print(f"the avg is :{average}")

# string
a= 'hi'
b='by'
c=a+b
print(c)
'hi'*4


name= 'nitin'
age=20
print('Name=%s and age=%d'%(name,age))
print('name=%s and age%d'%('avi',8))


a='Abe'
a+=input('Naam bata')
a+=' ,aa ja bsdk'
print(a)

#indexing

b='hello,world!'
print(b[1:5])
print(b[-5:-1])

b=1
print(b)



a='hello,nitin\"how are you\"'
print(a)


s='Hello'
l=s.split("l")
print(l)

s= 'h e l l o'
l= s.split('e')
print(l)
s= 'nitin'
l=s.upper()
print(l)



a=input('wifi name')
a+=  "pasword="
print(a)

a=input('wifi name')
b=input('Pasword')

print('incorect')

a= input('Network name =')
b= input('Pasword=')
if(b=='Nitin'):
    print('JE BAAT')
else:
    print(" chal haat BKL")'''




n=int(input('Enter value'))
total=0
for i in range(n):
    number = float(input('values'))
    total+=number
average= total/n
print(f"the avg is :{average}")















