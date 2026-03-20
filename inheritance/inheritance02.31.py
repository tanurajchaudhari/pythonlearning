'''
class Demo:
    def __init__(self):
        self.x=10
        self._y=20
        self.__z=30
print(dir(Demo))
obj=Demo()
print(dir(obj))
print(obj.x)
print(obj._y)
print(obj._Demo__z)
'''
'''
class Demo:

    def __init__(self):
        self.x=10
        self._y=20
        self.__z=30
    def __fun():
        print("In Fun function")
print(dir(Demo))
obj=Demo()
print()
print(dir(obj))
print(obj.x)
print(obj._y)
print(obj._Demo__z)
obj.__fun()
'''

'''
class Demo:
     
    def __init__(self):
        self.x=10
        self._y=20
        self.__z=30
    def __fun(self):
        print("In Fun function")

print(dir(Demo))
obj=Demo()
print()
print(dir(obj))
print(obj.x)
print(obj._y)
print(obj._Demo__z)
obj._Demo__fun()
'''
'''
class Demo:
    p=2000
    def __init__(self):
        self.x=10
        self._y=20
        self.__z=30
    @classmethod
    def __fun(self):
        print("In Fun function")
        print(self.p)
print(dir(Demo))
obj=Demo()
print()
print(dir(obj))
print(obj.x)
print(obj._y)
print(obj._Demo__z)
Demo._Demo__fun()
'''
'''
class Demo:
    
    def __init__(self):
        self.x=10
        self._y=20
        self.__z=30
    @classmethod
    def __fun(self):
        print("In Fun function")

    def __eq__(self,obj):
        print("Equal methods ")
obj1=Demo()
obj2=Demo()
print(obj1==obj2)
'''
'''
class Demo:

    def __init__(self):
        self.x=10
        self._y=10
        self.__=30
    @classmethod
    def __fun(self):
        print("In Fun function")

x=10
y=10
print(x==y)
print(x.__eq__(y))
'''
#>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> Multiple inheritance >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
'''
class Parent1:
    def __init__(self):
        print("In Constructor :Parent 1")
    def dispData(self):
        print("In DispData ")
class Parent2:
    
    def __init__(self):
        print("In Constructor :Parent 2")
    def printData(self):
        print("In printData")
class child(Parent1,Parent2):
    pass
obj=child()
obj.dispData()
obj.printData()
'''

'''
class Parent1:
    def __init__(self):
        print("In Constructor :Parent 1")
    def dispData(self):
        print("In DispData ")
class Parent2:

    def __init__(self):
        print("In Constructor :Parent 2")
    def printData(self):
        print("In printData")
class child(Parent2,Parent1):
    pass
obj=child()
obj.dispData()
obj.printData()
'''

'''
class Demo:

     def __init__(self):
        self.x=10
class Demochild(Demo):
    def __init__(self):
        self.y=20
        super().__init__()
    def printData(self):
        print(self.x)
        print(self.y)
obj=Demochild()
obj.printData()
'''


'''
class object:
    pass
class Demo(object):

     def __init__(self):
        self.x=10
        super().__init__()
class Demochild(Demo):
    def __init__(self):
        self.y=20
        super().__init__()
    def printData(self):
        print(self.x)
        print(self.y)
obj=Demochild()
obj.printData()

'''
'''
class Demo(object):

     def __init__(self):
        self.x=10
        super().__init__()
class Demochild(Demo):
    def __init__(self):
        self.y=20
        super().__init__()
    def printData(self):
        print(self.x)
        print(self.y)
obj=Demochild()
obj.printData()
print(type(obj))
print(Demochild.mro())
'''

'''
class type:
    def __init__(self,x):
        print("Hello type")
class Demo(object):
    def __init__(self):
        self.x=10
        super().__init__()
class DemoChild(Demo):
    def __init__(self): 
        self.y=20
        super().__init__()
    def printData(self):
        print(self.x)
        print(self.y)
obj=DemoChild()
obj.printData()
print(type(obj))
'''
'''
class A:
    def fun(self):
        print("In fun :A")
class B:
    def fun(self):
        print("In fun : B")
class C:
    def fun(self):
        print("In fun : c")
        
class D(A,B):
    def fun(self):
        print("In fun :D")
        super().fun()
class E(B,C):
    def fun(self):
        print("In fun: E")
        super().fun()

class F(D,E):
    def fun(self):
        print("In fun: F")
        super().fun()

obj=F()
obj.fun()
print(F.mro())
'''









































