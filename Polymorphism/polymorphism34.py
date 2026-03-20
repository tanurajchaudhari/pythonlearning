'''
class Demo:
    def fun(self):
        print("In fun : Demo")
class Memo:
    def fun(self):
        print("In fun : Memo")

def callFun(obj):
    obj.fun()
obj1=Demo()
obj2=Memo()
callFun(obj1)
callFun(obj2)
'''

'''
class Demo:
    def fun(self):
        print("In fun : Demo")
class Memo:
    def gun(self):
        print("In gun : Memo")

def callFun(obj):
    if(id(obj)==id(obj2)):
        obj.gun()

    elif(id(obj)==id(obj1)):
        obj.fun()
obj1=Demo()
obj2=Memo()
callFun(obj2)
'''
'''

class Demo:
    def fun(self):
        print("In fun : Demo")
class Memo:
    def gun(self):
        print("In gun : Memo")

def callFun(obj):
    if hasattr(obj,'fun'):
        obj.fun()
    elif hasattr(obj,'gun'):
        obj.gun()
        
obj1=Demo()
obj2=Memo()
callFun(obj2)


'''
'''
class Demo:
    def fun(self):
        print("In fun : Demo")
class Memo:
    def gun(self):
        print("In gun : Memo")

def callFun(obj):
    if isinstance(obj,Demo):
        obj.fun()
    elif isinstance(obj,Memo):
        obj.gun()
    else:
        print("Function not found")

obj1=Demo()
obj2=Memo()
callFun(obj1)
'''
#>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>Operator Overloading>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
'''
x="Shashi"
print(type(x))
x=[]
print(type(x))

'''
'''
class Demo:
    def fun(self):
        print("In fun : Demo")
class Memo:
    def gun(self):
        print("In gun : Memo")

obj1=Demo()
obj2=Memo()
print(obj1==obj2)
'''
'''
class Demo:
    x=10
class Memo:
    x=20
obj1=Demo()
obj2=Demo()
print(obj1==obj2)
'''
'''
class Demo:
    x=10
class Memo:
    x=20
obj1=Demo()
obj2=obj1
print(obj1==obj2)
'''

'''
class Demo:
    x=10
    def __eq__(self,obj):
        print("I am here")
        return id(self)==id(obj)
class Memo:
    x=20

obj1=Demo()
obj2=Memo()
#obj2=obj1
print(obj1==obj2)
'''
'''
x=10
y=20
print(x==y)
'''
'''
x="Shashi"
y=10
print(x+y)
'''
'''
x=10
y=20
print(x+y)
'''
'''
x=20
y=10.5
print(x+y)
'''
'''
x=10
y="Tanuraj"
print(x+y)
#print(y+x)
'''
'''
def add(x,y=None,z=None):
    print(x+y+z)
add(10)

'''
'''
def add(x,y=None,z=None):
    print(x+y+z)
add(10,20,30)

'''
'''
def add(x,y=None,z=50):
    print(x+y+z)
add(10,20)
'''
'''
def add(x,y=30,z=None):
    print(x+y+z)
add(10,20)
'''
#>>>>>>>>>>>>>>>>>>>>>>Method overriding in python>>>>>>>>>>>>>>>>>>>>
'''
class parent():
    def property(self):
        print("Gold,car,Banglow")
    def career(self):
        print("Engg")
class child(parent):
    def career(self):
        print("YOutuber")
obj1=child()
obj1.property()
obj1.career()

'''
'''
class parent():
    def property(self):
        print("Gold,car,Banglow")
    def career(self):
        print(Engg)
class child(parent):
    def career(self):
        print("YOutuber")
child obj1=child()   #error occure
obj1.property()
obj1.career()

'''
'''
class parent():
    def property(self):
        print("Gold,car,Banglow")
    def career(self):
        print(Engg)
class child(parent):
    def career(self):
        print("YOutuber")
        return 10
obj1=child()
obj1.property()
obj1.career()

''
'''
class parent():
    def property(self):
        print("Gold,car,Banglow")
    def career(self):
        print(Engg)
    @abstractmethod
    def marry(self):
        pass
class child(parent):
    def career(self):
        print("YOutuber")
obj1=child()
obj1.property()
obj1.career()
'''















