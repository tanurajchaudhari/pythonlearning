
'''
class Company(object):
    x=10
    def __init__(self,compName,loc):
        print("In comstructor")
        self.compName=compName
        self.loc=loc
    def compInfo(self):
        print(self.compName)
        print(self.loc)


class Employee(Company):
    pass
obj1=Company("Mocrosoft","Pune")
obj2=Company("Mocrosoft","Banglore")
Company.compInfo()      # you are not caling it on object  instance methodd 
'''
'''
class Company(object):
    x=10
    def __init__(self,compName,loc):
        print(" In Constructor")

        self.compName=compName
        self.loc=loc
    def compInfo(self):
        print(self.compName)
        print(self.loc)


class Employee(Company):
    pass
obj1=Company("Mocrosoft","Pune")
obj2=Company("Mocrosoft","Banglore")
obj1.compInfo()
obj2.compInfo()

'''


#code4
class Company(object):
    x=10
    def __init__(self,compName,loc):
       print("In constructor")
       self.compName=compName
       self.loc=loc
    @classmethod
    def compInfo(self):
        print(self.compName)
        print(self.loc)


class Employee(Company):
    pass

obj1=Company("Mocrosoft","Pune")
obj2=Company("Mocrosoft","Banglore")
obj1.compInfo()
obj2.compInfo()





















