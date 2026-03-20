#syntax error
'''
def fun()
    print("Hellow")
fun()
'''
#indentation error
'''
def fun():
    print("Hellow")
        print("World")
print("Start code")
fun()
'''
#type error
'''
def fun(a,b):
    print(a)
    print(b)
print("Start code")
fun(10,20)
fun(30)   #sing one required positional arguments 
print("Code end")
'''
'''
def fun(a,b):
    print(a+b)
print("Start code")
fun(10,20)
fun(10,"Kanha")  # unsupported operants
print("End code")
'''
'''
#attribute error
class Demo:
    def fun(self):
        print("In fun ")
print("Start code")
obj=Demo()
obj.gun()
fun()
print("end code")
'''
'''
class Demo:
    def fun(self):
        print("In fun")
    def gun(self):
        print("In gun")
obj=Demo()
obj.gun()
obj.None    # invalid syntax 
obj.gun()
'''
#index error
'''
list =[10,"Kanha",20,"Ashish"]
print(list[0])
print(list[1])
print(list[2])
print(list[3])
print(list[4])
print("End code")

'''
#Key error
'''
players={18:"Virat",4:"Rohit",7:"MSD"}
print(players)
print(players[4])
print(players[1])
'''
'''
from program6a import Demo,Memo
print("Start code")
obj1=Demo()
obj1.fun()
obj1.gun()
'''
'''
from program6a import Memo
print("start code ")
obj1=Demo()
obj1.run()
obj1.mun()

#import error
#from program6a import Demo,Memo,Reno
'''
'''
#ValueError

def add(x,y):
    return x/y
num1=int(input("Enter num 1: "))
num2=int(input("Enter num 2: "))
retVal=add(num1,num2)
print(retVal)
'''
'''
#exception handling 
print("Start code ")
empid=10
name="Kanha"
try:
    ans=empid+name
except:
    print("exception handled")
print("End code")
'''
