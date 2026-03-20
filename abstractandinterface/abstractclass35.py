'''
from abc import ABC,abstractmethod
class famillyMember(ABC):
    @abstractmethod
    def marriagePreparation(self):
        pass

class son(famillyMember):
    def marriagePreparation(self):
        print("Son is arranging the venue , inviting guest and planning the ceremony")


class Daughter(famillyMember):
    def marriagePreparation(self):
        print("Daughter is selecting wedding attire, planning decorations ,and sending invititions")
obj1=son()
obj2=Daughter()
obj1.marriagePreparation()
obj2.marriagePreparation()
'''
'''
#code 1
class parent:
    def marry(self):
        print("Deepika")
class child(parent):
    def marry(self):
        print("Alia")
obj=parent()
obj1=child()
obj.marry()
obj1.marry()
'''
'''
#code2 
class parent:
    def marry(self):
        pass
class child(parent):
    def marry(self):
        print("Alia")
obj=parent()
obj.marry()
'''
'''
#code4
class parent:
    def marry(self):
        pass
class child(parent):
    def marry(self):
        print("Alia")
#parent obj
obj=parent()
obj.marry()
'''


'''
class parent:
    def marry(self):
        pass
class child(parent):
    def marry(self):
        print("Alia")
var obj
obj=parent()
obj.marry()


'''
'''
#code 5
class parent:
    def marry(self):
        pass
class child(parent):
    def marry(self):
        print("Alia")

obj1=child()
obj2=parent()
obj1.marry()
obj2.marry()
'''

'''
from abc import *
class Demo(ABC):
    def __init__(self):
        print("Constructor Demo")
    
    @abstractmethod
    def fun(self):
        pass

Demo()
'''
'''
from abc import ABC,abstractmethod
class Hyundai(ABC):
    def slogan(self):
        print("slogan")
    @abstractmethod
    def carType(self):
        pass
class Suv(Hyundai):
    def carType(self):
        print("SUV car")
class sedan(Hyundai):
    def carType(self):
        print("Sedan type")

obj=sedan()
obj.carType()
'''
'''
from abc import ABC,abstractmethod
class Hyundai(ABC):
    def slogan(self):
        print("slogan")
    @abstractmethod
    def carType(self):
        pass
class Suv(Hyundai):
    def carType(self):
        print("SUV car")
class sedan(Hyundai):
    def carType(self):
        print("Sedan type")

print(type(ABC))
'''
'''
from abc import *
class Hyundai(ABC):
    def slogan(self):
        print("New thinking ,New possibilities")
    @abstractmethod
    def carType(self):
        pass
class verna(Hyundai):
    def carType(self):
        print("Sedan car")
class creta(Hyundai):
    def carType(self):
        print("Sport Car")
print(creta.mro())
print(type(creta))
'''





