'''
class parent1:
    def method(self):
        print("Method : parent 1")
class parent2:
    def method(self):
        print("Method : parent2")
class child(parent1,parent2):
    pass

obj=child()
obj.method()

'''
'''
class Data:
    pass
class Demo(Data):
    pass
print(Demo.__class__)
'''
'''
class Data:
    pass
class Demo(Data):
    pass
print(Data.__base__)

'''
'''
class Data:
    pass
class Demo(Data):
    pass
#print(Demo.__base__)
print(dir(type))

'''
'''
class Manager:
    def fun(self):
        print("In fun manager")
class tl1(Manager):
    pass
class tl2(Manager):
    pass

class tl3(tl1,tl2):
    pass
obj=tl3()
obj.fun()
'''
'''
class Data:
    pass
print(dir(object))
print()
print(dir(Data))

'''

'''

class MyClass:
    def __eq__(self,other):
        print("In equal method")
        return True

obj1=MyClass()
obj2=MyClass()
print(obj1==obj2)
'''

'''
class Demo:
    pass
obj1=Demo()
obj2=Demo()
obj3=obj1
print(id(obj1))
print(id(obj3))
print(obj1==obj3)
'''
'''
class Demo:
    def __eq__(self,obj):
        print("I am here")
        return True
obj1=Demo()
obj2=Demo()
print(id(obj1))
print(id(obj2))
print(obj1==obj2)
'''
'''
class Demo:
    def __ne__(self,obj):
        print("I am here")
        return True
obj1=Demo()
obj2=Demo()
print(id(obj1))
print(id(obj2))
print(obj1!=obj2)
'''
'''
class Demo:
    pass
obj=Demo()
print(type(obj))
'''
'''
class Demo:
    pass
obj=Demo()
print(type(Demo))
'''
'''
class Demo:
    pass

print(type(Demo))
print(type(type))
'''
'''
class Manager:
    def project(self):
        print("In project : Manager")
class TeamLead1(Manager):
    pass
class TeamLead2(Manager):
    def project(self):
        print("In project :TeamLead2")
class Developer(TeamLead1,TeamLead2):
    pass
obj=Developer()
obj.project()
'''
'''
class Manager:
    def project(self):
        print("In project : Manager")
class TeamLead1(Manager):
    pass
class TeamLead2(Manager):
    def project(self):
        print("In project :TeamLead2")
class Developer(TeamLead1,TeamLead2):
    def project(self):
        print("In project : Developer")
obj=Developer()
obj.project()
'''
'''
class Manager:
    def project(self):
        print("In project : Manager")
class TeamLead1(Manager):
    pass
class TeamLead2(Manager):
   pass

 #  def project(self):
      
#       print("In project :TeamLead2")

class Developer(TeamLead1,TeamLead2):
    def project(self):
        print("In project : Developer")
obj=Developer()
obj.project()
 '''
#>>>>>>>>>Works in python3 


'''
class Manager:
    def project(self):
        print("In project : Manager")
class TeamLead1(Manager):
    pass
class TeamLead2(Manager):
    def project(self):
        print("In project :TeamLead2")
class Developer(TeamLead1,TeamLead2):
    def project(self):
        print("In project : Developer")
        super().project()
obj=Developer()
obj.project()
'''





#>>>>>>>>>>>>>>>>work in python2 and 3 >>>>>>>>>>>>>>>>>>>>>>
'''
class Manager(object):
    def project(self):
        print("In project : Manager")
class TeamLead1(Manager):
    pass
class TeamLead2(Manager):
    def project(self):
        print("In project :TeamLead2")
class Developer(TeamLead1,TeamLead2):
    def project(self):
        print("In project : Developer")
        super(Developer,self).project()
obj=Developer()
obj.project()

'''

'''
class Manager:
    def project(self):
        print("In project : Manager")
class TeamLead1(Manager):
    def project(self):
        print("In project :TeamLead1")
class TeamLead2(Manager):
    def project(self):
        print("In project :TeamLead2")
class Developer(TeamLead1,TeamLead2):
    pass
         
obj=Developer()
obj.project()
'''


'''

class Boss:
    def report(self):
        print("Boss : Report")
class Manager1(Boss):
    def report(self):
        print("Manager1 :Report")
class Manager2(Boss):
    def report(self):
        print("Manager2 :Report")
class Manager3(Boss):

    def report(self):
        print("Manager3 :Report")

class TeamLead1(Manager1,Manager3):
    def report(self):
        print("TeamLead1: Report")
class TeamLead2(Manager2,Manager3):
    def report(self):
        print("TeamLead2:report")
class Developer(TeamLead1,TeamLead2):
    def report(self):
        print("Developer: report")
print(Developer.__mro__)
print(Developer.mro())
'''


class Boss:
    def report(self):
        print("Boss : Report")
class Manager1(Boss):
    def report(self):
        print("Manager1 :Report")
class Manager2(Boss):
    def report(self):
        print("Manager2 :Report")
class Manager3(Boss):

    def report(self):
        print("Manager3 :Report")

class TeamLead1(Manager1,Manager3):
    def report(self):
        print("TeamLead1: Report")
class TeamLead2(Manager2,TeamLead1):
    def report(self):
        print("TeamLead2:report")
class Developer(TeamLead1,TeamLead2):
    def report(self):
        print("Developer: report")
print(Developer.__mro__)
#print(Developer.mro())






























