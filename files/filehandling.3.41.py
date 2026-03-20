'''
fileobj=open("userData.txt","w")
while True:
    data=input("Enter  data to write ")
    fileobj.write(data)
    fileobj.write("\n")
    boolVal=input("Want to write more data?? Y?N")
    if boolVal=='n':
        break

'''
'''
fileobj1=open("userData.txt","r")
fileobj2=open("copyData.txt","w")
maang=fileobj1.readlines()
for company in maang:
    fileobj2.write(company)
fileobj1.close()
fileobj2.close()
'''
'''
print("Start code")
try:
    fileobj=open("userData.txt","r")
    print(fileobj.read())
except FileNotFoundError:
    print("File not found")
print("End Code")

'''
'''

print("Start code")
try:
    fileobj=open("userData.txt","r")
    print(fileobj.read())
except FileNotFoundError:
    print("File not found")
fobj=open("userData.txt","a")
fobj.write("Apple")
print("End Code")

'''
#>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>With Statements>>>>>>>>>>>>>..
'''
with open("userData.txt","r") as fileobj:
    print(fileobj.read())
'''
'''
import io
print("Start code ")
fileobj=open("userData.txt","w")
try:
    fileobj.read()
except io.UnsupportedOperation:
    print("Not Readable")
print("End code")
'''
#>>>>>>>>>>>>>>>>>>>>.PICKLE>>>>>>>>>>>>>>>>>>>>....
'''
import os
if os.path.isfile("userData.txt"):
    print("File is present")
else:
    print("File is absent")
'''
'''
import Employee,pickle
fileobj=open("EmpData.txt","wb")
empObj=Employee.Employee(12,"Akash",20)
pickle.dump(empObj,fileobj)
fileobj.close()
'''
import Employee,pickle
fileobj=open("EmpData.txt","rb")
obj=pickle.load(fileobj)
obj.disPlay()
try:
    pickle.load(fileobj)
except pickle.UnpicklingError:
    print("End of file")
