##list method
'''
l=[3,5,24,5,3]
a=len(l)
print(a)
print(l.pop())
print(l)
'''
#opening a file form current directory
'''
f=open("Day","r")
print(f.read())
f.close()
'''
'''
f=open("Day","r")
print(f.read(10))
f.close()
'''
'''
f=open("Day","r")
print(f.readline())
f.close()
'''

#To write new file
'''
f=open("Day55.py","w")
f.write("print")
f.close()
'''


# to seperate even and odd from a file
'''
f=open("number.txt","w")
f.write("1 2 3 4 5 6 7 8 9 10")
f.close()
'''

'''
f=open("number.txt","rt")
f1=open("even.txt","at")
f2=open("odd.txt","at")
for i in f :
    for j in i.split():
        if (int(j)%2==0):
            f1.write(j)
        else:
            f2.write(j)        
f1.close()
f2.close()
'''
'''
f=open("ASCII.txt ","w")
f.write("67,4,5,q55,6q6,q6q6,6,q,q6,6q,6q66q,6q")
f.close()

'''

### EXECPETION ERROR

'''
num=int(input("enter no"))
deno=int(input("enter no"))
try:
    quo=num/deno
    print("quotient:",quo)
except ZeroDivisionError:
    print("denominator cant be zero") 
finally:
    print("final executed")

'''
'''
try:
    num=int(input("enter the number =  " ))
    demo=int(input("enter the number = "))
    quo=num/demo
    print("quotient:",quo)
except ZeroDivisionError:
    print("denominator can't be zero ")
except ValueError:
    print("only numeric value allow")
finally:
    print("final executed")            


'''
















































































































































