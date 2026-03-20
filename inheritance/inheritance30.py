'''
class Parent:
    
    x=10
    y=20
    def dispData(self):
        print(self.x)
        print(self.y)
class child(Parent):
    pass
obj=child()
obj.dispData()

'''
'''
#code4
class Parent:

    x=10
    y=20
    def dispData(self):
        print(self.x)
        print(self.y)



class child(Parent):
    x=30
    y=40

obj=child()
obj.dispData()

'''
'''
class Parent:

    x=10
    y=20
    @classmethod
    def dispData(cls):
        print(cls.x)
        print(cls.y)
class child(Parent):
    x=30
    y=40
obj=child()
obj.dispData()
'''
'''
#code
class Parent:

    x=10
    y=20
    @classmethod
    def dispData(cls):
        print(cls.x)
        print(cls.y)
class child(Parent):
    x=30
    y=40
    @classmethod
    def dispData(cls):
        print(cls.x)
        print(cls.y)

obj=Parent()
obj.dispData()
'''
'''
class Parent:

    x=10
    y=20
    @classmethod
    def dispData(cls):
        print(cls.x)
        print(cls.y)
class child(Parent):
    x=30
    y=40
    @classmethod
    def dispData(cls):
        print(cls.x)
        print(cls.y)

obj=child()
obj.dispData()

'''
'''
class Parent:

    x=10
    y=20
    @classmethod
    def dispData(cls):
        print("In parent display data")
        print(cls.x)
        print(cls.y)
class child(Parent):
    x=30
    y=40
    @classmethod
    def dispData(cls):
        print("In child display data")
        super().dispData()
       
        print(cls.x)
        print(cls.y)
        #super().dispData()

obj=child()
obj.dispData()
'''


'''
#code 11
class Demo:
    z=30
    def __init__(self):
        self.x=10
        self.y=20
class DemoChild(Demo):
    def __init__(self):
        self.a=30
        self.b=40
        super().__init__()

    def dispPlay(self):
        print(self.x)
        print(self.y)
        print(self.a)
        print(self.b)
        print(self.z)
obj=DemoChild()
obj.dispPlay()

'''
'''

class xyz:
    print("Hello , core2Web")
    def __init__(self):
        print("In constructor")
print("Start code ")

'''
#code13
'''
class Demo:
    x=10
    type(x)
    print("Start class")
    def __init__(self):
        print("In consructor")
    print("End class")
print("Start code ")
obj=Demo()
print("End Code")
'''

#code 14
'''
class Demo:
    def __init__(self):
        print("In Constructor")
print("Start code")
obj=Demo()
print("End code")
'''
#code 15
'''
class Demo:
    print("Start Class")
    def __init__(self):
        print("In constructor")
    print("End Class")
print("start code")
obj=Demo()
print("End code")

'''

#codde19
'''
class demo:
    x=10
    print(type(x))
    print("Start class")
    def __init__(self):
        print("In Constructor ")
    print("End Class")
print("Start code ")
obj=demo()
print("End code ")
'''
'''
#code 20
def fun():
    print("In Fun Function")
class demo:
    fun()
    print("Start class")
    def __init__(self):
        print("In Constructor ")
    print("End Class")
print("Start code ")
obj=demo()
print("End code ")
'''
'''
class Demo:
    def __init__(self):
        print("In Constructor")
    def __del__(self):
        print("In Destructor ")
obj1=Demo()
obj2=Demo()
'''
'''
#code 22
class Demo:
    def __init__(self):
        print("In Constructor")
    def __del__(self):
        print("In Destructor ")
obj1=Demo()
obj2=Demo()
obj3=obj1
#del obj1
obj1.__del__()
print("End Code")
'''

'''
class Demo:
    def __init__(self):
        print("In Constructor")
    def __del__(self):
        print("In Destructor ")
obj1=Demo()
obj2=Demo()
obj3=obj1
del obj1
print("End code")

'''
'''
class Demo:
    def __init__(self):
        print("In Constructor")
    def __del__(self):
        print("In Destructor ")

def fun():
    print("Start Fun")
    obj=Demo()
    print("End Fun ")

fun()
print("End Code")

'''

'''
class Demo:
    def __init__(self):
        print("In Constructor")
    def __del__(self):
        print("In Destructor ")

def fun():
    print("Start Fun")
    obj=Demo()
    print("End Fun ")
    return obj

retobj=fun()
print("End Code")
'''
#>>>>>>>>>>>>>>>>>>>>>>>>>>>>Access Modifier>>>>>>>>>>>>>>
'''
class Demo:
    z=30
    def __init__(self):
        self.x=10
        self.y=20
obj=Demo()
print(obj.x)
print(obj.y)
print(obj.z)
'''
'''
class Demo:
    z=30
    def __init__(self):
        self.x=10
        self.__y=20
obj=Demo()
print(obj.x)
print(obj.__y)
print(obj.z)
'''
'''
class Demo:
    z=30
    def __init__(self):
        self._x=10
        self.__y=20
obj=Demo()
print(obj.z)
print(obj._x)
print(obj.__y)
'''
'''
class Demo:
    z=30
    def __init__(self):
        self._x=10
        self.__y=20
obj=Demo()
print(obj._x)
print(obj._Demo__y)
print(obj.z)


'''
class Demo:
    z=30
    def __init__(self):
        self._x=10
        self.__y=20
print(dir(Demo))
obj=Demo()

print(dir(obj))









