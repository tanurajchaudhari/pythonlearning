#code 1
'''
fileobj=open("Incubator.txt","r")
print(fileobj.read())
'''
#code 3
'''
fileobj=open("Incubator.txt","r")
print(fileobj.read(),end="")
'''
#code 4
'''
fileobj=open("Incubator.txt","w")
print(fileobj.read(),end="")
'''
#code 5
'''
fileobj=open("Incubator.txt","w+")
print(fileobj.read(),end="")
'''

#code 6
'''
fileobj=open("Incubator.txt","w+")
fileobj.write("Mobile\n")
fileobj.write("Frontend\n")
fileobj.write("Backend\n")
'''


#code 7
'''
fileobj=open("Incubator.txt","w+")
fileobj.write("Mobile\n")
fileobj.write("Frontend\n")
fileobj.write("Backend\n")
#fileobj.close()
print(fileobj.read(),end="")
#fileobj.close()
'''
#code 8
'''
fileobj=open("Incubator.txt","a")
fileobj.write("MobileDev\n")
fileobj.write("FrontendTechnology\n")
fileobj.write("BackendTechnology\n")
fileobj.close()
'''
#code 9
'''
fileobj=open("Incubator.txt","r+")
fileobj.write("MobileDev\n")
fileobj.write("FrontendDev\n")
fileobj.write("BackendDev\n")

fileobj.close()
'''
#code 10
'''
fileobj=open("Incubator.txt","w")
fileobj.write("Flutter\n")
fileobj.write("ReactJs\n")
fileobj.write("SpringBoot\n")
fileobj.close()
'''
#code 11
'''
fileobj=open("Incubator.txt","a")
fileobj.write("Flutter\n")
fileobj.write("ReactJs\n")
fileobj.write("SpringBoot\n")
fileobj.close()
'''


#code 12
'''
fileobj=open("Incubator.txt","r+")
#fileobj.write("Flutter\n")
#fileobj.write("ReactJs\n")
#fileobj.write("SpringBoot\n")
#fileobj.close()
print(fileobj.read(),end="")
'''
#code 13
'''
fileobj=open("Incubator.txt","r+")
fileobj.write("Flutter...\n")
fileobj.write("ReactJs...\n")
fileobj.write("SpringBoot...\n")
#fileobj.close()
print(fileobj.read(),end="")
'''
#code 14
'''
fileobj=open("Incubator.txt","r+")
print(fileobj.tell())
print(fileobj.read(),end="")
print(fileobj.tell())
'''
#code 15
'''
fileobj=open("Incubator.txt","r+")
fileobj.seek(11)
print(fileobj.read(),end="")
'''
#code 16
'''
fileobj=open("Incubator.txt","r+")
fileobj.seek(20,0)
print(fileobj.read(),end="")
'''
#code 17
'''
fileobj=open("Incubator.txt","r+")
fileobj.seek(11,0)
print(fileobj.read(7))
'''
#code 18
'''
fileobj=open("Incubator.txt","r+")
fileobj.seek(11,0)
print(fileobj.read(10))
'''
#code 19
'''
fileobj=open("Incubator.txt","r+")
fileobj.seek(10,0)
print(fileobj.read(10))
print(fileobj.tell())
'''
#code 20
'''
fileobj=open("Incubator.txt","r+")
fileobj.seek(11,0)
print(fileobj.read(10))
print(fileobj.tell())
'''
#code 21
'''
fileobj=open("Incubator.txt","r+")
fileobj.seek(11,0)
print(fileobj.read(10))
print(fileobj.tell())
print(fileobj.read(10))
print(fileobj.tell())
'''
#code 22
'''
fileobj=open("Incubator.txt","r")
print(fileobj.readline())
'''
#code 23
'''
fileobj=open("Incubator.txt","r")
print(fileobj.readlines())
'''
#code 24
'''
fileobj=open("Incubator.txt","r")
print(fileobj.readline(3))
'''
#code 25
'''
fileobj=open("Incubator.txt","r")
print(fileobj.readlines(3))
'''
#code 26
'''
fileobj=open("Incubator.txt","r")
print(fileobj.readlines(3))
'''
#code 27
'''
fileobj=open("Incubator.txt","r")
print(fileobj.readlines(13))
'''
#code 28
'''
fileobj=open("Incubator.txt","r")
fileobj.seek(-10,2)
print(fileobj.read())
'''
#code 29
'''
fobj=open("Biencaps.txt","w")
fobj.write("Mobile")
fobj.write("Web")
fobj.write("Backend")
fobj.close()
'''
#code 30
'''
fobj=open("Biencaps.txt","rb")
print(fobj.read())
fobj.close()
'''
#code 31
'''
fobj=open("Biencaps.txt","rb")
print(fobj.read().decode("UTF-8"))
fobj.close()
'''
#code 32
''''
fobj=open("Biencaps.txt","rb")
print(fobj.read().decode("UTF-8"))
fobj.close()
'''
#code 33
'''
fobj=open("Incubator.txt","rb")
fobj.seek(-11,2)
print(fobj.read().decode("UTF-8"))
'''
#code 34
fobj=open("Incubator.txt","rb")
fobj.seek(-11,2)
print(fobj.read().decode("UTF-8"))
fobj.seek(-11,1)
print(fobj.read().decode("UTF-8"))
