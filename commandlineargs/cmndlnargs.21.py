'''
x,y,z=[int(data) for data in input("Enter  values").split(" ")]
a=[input("Enter values : ").split(" ")]
print(x)
print(y)
print(z)
print(a)
'''

#>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>commandLine Arguments>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
'''
import sys
print(sys.argv)
size=len(sys.argv)
add=0
add1=0
for i in range (1,size):
    add=add+int(sys.argv[i])
print(add)

for i in range(1,size):
    if(int(sys.argv[i])%2==0):
        add1=add1+int(sys.argv[i])
print(add1)
'''



#>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>> CLASSESS AND OBJECTS >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
'''
class Employee:
    name="Tanuraj"
    empid=9
    sal=20
    def work(self):
        print("Frontend Dev")
obj=Employee()
obj.work()
'''
'''
class Employee:
    def __new__(cls):
        print("Creator")
        print(cls)
        return object.__new__(cls)
    def __init__(self):
        print("Constructor")
        print(self)
Employee()
'''

'''
class Employee:
    def __new__(self):
        print("Creator")
        return object.__new__(self)
    def __init__(self):
        print("Constructor")
Employee()
'''

