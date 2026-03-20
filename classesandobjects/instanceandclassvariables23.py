#>>>>>>>>>>>>>>>>>>>>>>>>>>Constructor and instance variable>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
'''
class Employee:
    def __init__(self, empid,empName):
        print("In Constructor")
        self.empid=empid
        self.empName=empName
    def empInfo(self):
        print(self.empid)
        print(self.empName)
emp1=Employee(12,"Kanha")
emp2=Employee(15,"Akash")
emp1.empInfo()
emp2.empInfo()
'''

#>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>class variables >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
'''
class Company:
    compName="Facebook"
    def __init__(self):
        print("In Constructor")
        self.empid=12
        self.empName="Kanha"
    def compInfo(self):
        print(self.empid)
        print(self.empName)
       # print(compName)                   #error occured 
        print(Company.compName)
        print(self.compName)
obj=Company()
obj.compInfo()

'''
'''
class Company:
    compName="Facebook"
    def __init__(self):
        print("In Constructor")
        self.empid=12
        self.empName="Kanha"
    def compInfo(self):
    
        print(self.compName)

emp1=Company()
emp2=Company()
emp1.compInfo()
emp2.compInfo()
Company.compName="Google"

emp1.compInfo()
emp2.compInfo()
emp1.compName="Youtube"

emp1.compInfo()
emp2.compInfo()

print(emp1.compName)
print(emp1.__class__.compName)
print(getattr(type(emp1), "compName"))
'''














