#code1
'''
class Demo:
    def __init__(self):
        self.x=10
        self.y=20
    def setData(self,z):
        self.z=z
    def printData(self):
        print(self.x)
        print(self.y)
        print(self.z)
obj1=Demo()
obj1.printData()
'''
'''
#code2
class Demo:
    def __init__(self):
        print("In Constructor")
        self.x=10
        self.y=20
    def setData(self,z):
        self.z=z
    def printData(self):
        print(self.x)
        print(self.y)
        print(self.z)
obj1=Demo()
obj1.setData(30)
obj1.printData()
'''

'''
class parent:
    def __init__(self):
        print("In parent Constuctor 1")
    def __init__(self):
        print("In parent constructor 2")
obj1=parent()
obj2=parent()
'''

'''

class Parent:
    def __init__(self):
        print("In Constructor")
    def parentFun(self):
        print("In parent function")
class child(Parent):
    def __init__(self):
        print("In child constructor")
obj1=Parent()
obj1.parentFun()

'''



class Parent:
    def __init__(self):
        print("In Constructor")
    def parentFun(self):
        print("In parent function")
class child(Parent):
    def __init__(self):
        #super().__init__()
       # Parent.__init__(self)
       # Parent()
        print("In child constructor")
        #super().__init__()
        #Parent.__init__(self)
        #Parent()
    def childFun(self):
        print("In child Function")
obj1=child()
obj1.parentFun()
obj1.childFun()

























































