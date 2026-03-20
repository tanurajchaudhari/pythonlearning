'''
class Parent:
    def __init__(self):
        print("In  Parent Constructor ")
        self.x=100
        self.y=200
    def dispData(self):
        print(self.x)
        print(self.y)
class child(Parent):
    pass
obj=child()
obj.dispData()
'''

'''
#code2
class Parent:
    def __init__(self):
        print("In  Parent Constructor ")
        self.x=100
        self.y=200
    def dispData(self):
        print(self.x)
        print(self.y)
class child(Parent):
    pass
obj=child()
obj.dispData()
print(obj.dispData)
'''
'''
#code3
class Parent:
    def __init__(self):
        print("In  Parent Constructor ")
        self.x=100
        self.y=200
    def dispData(self):
        print(self.x)
        print(self.y)
class child(Parent):
    pass
obj=child()
obj.dispData()
del obj
obj.dispData()
'''



'''
#code 4
class Parent:
    z=30
    def __init__(self):
        print("In constructor of parent")
        self.x=10
        self.y=20
        
    def dispData(self):
        print(self.x)
        print(self.y)
    
    @classmethod
    def dispParent(cls):
        #print(cls.x)
        print(cls.z)

class child(Parent):
    pass
obj=child()
obj.dispData()
Parent.dispParent()
obj.dispParent()
'''
'''
#code 4
class Parent:
    z=30
    def __init__(self):
        print("In constructor of parent")
        self.x=10
        self.y=20

    def dispData(self):
        print(self.x)
        print(self.y)

    @classmethod
    def dispParent(cls):
        #print(cls.x)
        print(cls.z)

    def __del__(self):
        print("In destructor ")

class child(Parent):
    pass
obj=child()
obj.dispData()
Parent.dispParent()
'''
'''
#code5
class Parent:
    z=30
    def __init__(self):
        print("In constructor of parent")
        self.x=10
        self.y=20

    def dispData(self):
        print(self.x)
        print(self.y)

    @classmethod
    def dispParent(cls):
        #print(cls.x)
        print(cls.z)

    def __del__(self):
        print("In destructor ")

class child(Parent):
    pass
obj=child()
obj.dispData()
Parent.dispParent()
obj.__del__()
del obj
'''
'''
class Parent:
    z=30
    def __init__(self):
        print("In constructor of parent")
        self.x=10
        self.y=20

    def dispData(self):
        print(self.x)
        print(self.y)

    @classmethod
    def dispParent(cls):
        #print(cls.x)
        print(cls.z)

    def __del__(self):
        print("In destructor ")

class child(Parent):
    pass
obj=child()
obj.dispData()
Parent.dispParent()
obj.__del__()
del obj
obj1=Parent()
obj1=Parent()
print("Code samplay")
'''
'''
#code 6
class Parent:
    def __init__(self):
        self.x=10
        self.y=20
    def dispParent(self):
        print(self.x)
        print(self.y)
class child(Parent):
    def __init__(self):
        print("In child Constructor")
       # super().__init__()
        self.x=50
        self.y=60
        super().__init__()
obj=child()
obj.dispParent()
'''




















































