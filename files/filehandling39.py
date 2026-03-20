#code 1 
'''
friends=[]
friends.add("Kanha")
friends.add("Gandharv")
friends.add("sudarshan")
friends.add("Rahul")
print(friends)  ############### error list have no attribute add
'''
'''
code2
friends=[]
friends.append("Kanaha")
friends.append("suunny")
friends.append("prajwal")
friends.append("don")
print(friends)
'''
#code3
'''
friends=[]
for i in range(5):
    name=input("Enter name : ")
    friends.append(name)
print(friends)
'''
#code 4
'''
fileobj=open("Core2web.txt")
'''

#code 5
'''
fileobj=open("Core2web.txt","r")
'''
'''
#code 6
x=10
fileobj=open("core2web.txt","r")
print(type(x))
print(type(fileobj))
'''

#code7
'''
fileobj=open("core2web.txt","rb")
print(type(fileobj))
'''

#code 8
'''
fileobj=open("core2web.txt","r")
print(fileobj.read())
'''

#code 9
'''
fileobj=open("python.png","r")
print(fileobj.read())
'''
#code 10
'''
fileobj=open("python.png","r")
print(fileobj.read())
'''
#code 11
#f=open("Incubator.txt","w")

#code 12
#f=open("Incubator.txt","w")

#code 13
'''
f=open("Incubator.txt","r")
print(f.read())


f=open("Incubator.txt","w")
'''
#code 15
'''
fileObj=open("core2web.txt","r")
print(fileObj.read())
print(fileObj.read())
'''

#code 16
'''
fileObj=open("core2web.txt","r")
print(fileObj.read())
fileObj.seek(0)
print(fileObj.read())
'''

#code 17
'''
f1=open("core2web.txt","r")
f1.write("Dart")
'''
#code 18
'''
f1=open("core2web.txt","r+")
#read,readLines,readlines
print(f1.read())
'''
#code 19
'''
f1=open("core2web.txt","r+")
print(f1.tell())
print(f1.read())
print(f1.tell())
'''
#code 20
'''
f1=open("core2web.txt","r+")
print(f1.readline())
'''

#code 21
'''
f1=open("core2web.txt","r+")
data=f1.readline()
print("hello")
'''
#code 22
'''
f1=open("core2web.txt","r+")
data=f1.readline()
print(data)
print("hello")
'''

#code 23
'''
f1=open("core2web.txt","r+")
print(f1.readlines())  # it give list of data 
'''

#code 24
'''
f1=open("core2web.txt","r+")
f1.write("Go\n")
f1.write("Rubu\n")
f1.close


f1=open("core2web.txt","r+")

print(f1.read())
'''
#code 25
'''
f1=open("core2web.txt","w")
f1.write("Go\n")
f1.write("Ruby\n")
f1.write("pa\n")
f1.close()
f1=open("core2web.txt","r")
print(f1.read())
'''
#code 26
'''
f1=open("core2web.txt","a")
print(f1.read())
'''
#code 27
'''
f1=open("core2web.txt","a")

f1.write("Kanha")
f1.close()
'''

#code 28

f1=open("core2web.txt","a")
friends=["Ashish\n","Rahul\n","Sunil Kaka\n"]
f1.writelines(friends)







