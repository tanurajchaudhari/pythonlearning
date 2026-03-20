'''
def sumoftwo(x,y):
    print("In sum fuction")
    ans = x+y
    print(ans)
x=int(input("Enter the value for x = "))
y=int(input("Enter the value for y = "))
sumoftwo(x,y)
sumoftwo(x+10,y+20)
'''

'''
def sumofnum(x):
    sum=0
    for i in range(1,x+1):
        sum=sum+i
    print(sum)

val=int(input("Enter the value: - "))
sumofnum(val)
'''
'''
def divisibleby(x):
    if(x%4==0 and x%4==0):
        print("Divisible by both 4  and 5")
    else:
        print("Not divisible by ")
val = int(input("Ente rthe value : - "))
divisibleby(val) 
'''
'''
def playerInfo(playername,jerNo):
    print("PlayerName "," : ",playername)
    print("Jersey No. "," : ",jerNo)

playername=input("Enter the name of player  ;-")
jerNo=int(input("Enter the jerseynumber of player  :- "))
playerInfo(playername,jerNo)
'''
# return statement
'''
def factorial(x):
    fact =1
    for i in range(1,x+1):
        fact=fact*i
    return fact
x=int(input("Enter the value :- "))
print(factorial(x))

'''


# returning Multiple value fromfunction
'''
def addbyten(x,y,z):
    x=x+10
    y=y+10
    z=z+10
    return x,y,z

val1=int(input("Enter the value 1 :- "))
val2=int(input("Enter the value 2 :- "))
val3=int(input("Enter the value 3 :- "))
a,b,c= addbyten(val1,val2,val3)
print(a)
print(b)
print(c)
retVal=addbyten(val1,val2,val3)
for i in retVal:
    print(i)

'''
'''
#function parameter

def fun(x:int,y:int):
    print(x)
    print(y)
fun(50,80)
fun(100,200)
fun("Tanuraj","Gandharv")
fun("Gaurav",102)
'''
# Default parameter
'''
def add(x,y,z=100):
    print(x)
    print(y)
    print(z)
add(10,20,30)
add(10,20)
'''

def add(x,y=11,z=100):
    print(x)
    print(y)
    print(z)
add(10,20,30)
#add(10,20)
