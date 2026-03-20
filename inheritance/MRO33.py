'''
class parent1:
    def fun(self):
        print("In fun : parent1")

class parent2:
    def fun(self):
        print("In fun: parent2")
class child(parent1,parent2):
    def fun(self):
        print("In fun: child")
obj=child()
obj.fun()
'''
'''
class parent1:
    def fun(self):
        print("In fun : parent1")

class parent2:
    def fun(self):
        print("In fun: parent2")
class child(parent1,parent2):
    pass
        
obj=child()
obj.fun()
'''
'''
class parent1:
    def fun(self):
        print("In fun : parent1")

class parent2:
    def fun(self):
        print("In fun: parent2")
class child(parent2,parent1):
    pass
    
obj=child()
obj.fun()
'''
'''
class parent1:
    def fun(self):
        print("In fun : parent1")

class parent2:
    def fun(self):
        print("In fun: parent2")
class child(parent2,parent1):
    pass
    
obj=child()
obj.fun()
print(child.__mro__)
'''
'''
class ajoba:
    def fun(self):
        print("In fun : Ajoba")
class parent1(ajoba):
    def fun(self):
        print("In fun : parent1")

class parent2(ajoba):
    def fun(self):
        print("In fun: parent2")

class child(parent1,parent2):
    pass
obj=child()
obj.fun()
'''
'''
class ajoba:
    def fun(self):
        print("In fun : Ajoba")
class parent1(ajoba):
    pass

class parent2(ajoba):
    def fun(self):
        print("In fun: parent2")

class child(parent1,parent2):
    pass
obj=child()
obj.fun()
print(child.__mro__)
'''
'''
class ajoba:
    def fun(self):
        print("In fun : Ajoba")
class parent1(ajoba):
    pass

class parent2(ajoba):
    def fun(self):
        print("In fun: parent2")

class child(parent1,parent2):
    pass
obj=child()
obj.fun()
print(child.mro())

'''
'''
class Boss:
    def report(self):
        print("Mich ahe boss")
class Manager(Boss):
    def report(self):
        print("Manager: report to boss")
class TeamLead(Boss,Manager):
    def report(self):
        print("TeamLead: report to /boss and /manager")
class Developer(TeamLead):
    def report(self):
        print("Developer : report to Teamlead")
#print(Developer.__mro__)
obj=Developer()
obj.report();
'''
'''
class Boss:
    def report(self):
        print("Mich ahe boss")
class Manager(Boss):
    def report(self):
        print("Manager: report to boss")
class TeamLead(Manager,Boss):
    def report(self):
        print("TeamLead: report to /boss and /manager")
class Developer(TeamLead):
    def report(self):
        print("Developer : report to Teamlead")
print(Developer.__mro__)
'''
'''
class Boss:
    def report(self):
        print("Mich ahe boss")

class Manager1(Boss):
    def report(self):
        print("Manager1: report to boss")

class Manager2(Boss):
    def report(self):
        print("Manager12 report to boss")

class TeamLead1(Manager1,Manager2):
    def report(self):
        print("TeamLead1: report to manager1 and /manager2")

class TeamLead2(Manager2):
    def report(self):
        print("TeamLead2: report to manager2 ")

class Developer(TeamLead1,TeamLead2):
    def report(self):
        print("Developer : report to Teamlead1 and TeamLead2")
print(Developer.__mro__)
'''































