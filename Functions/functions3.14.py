'''
def Outer():
    def inner():

        print("Inner function")
    inner()
    print("In outer functions ")
Outer()

'''
#>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
#Function returning function
'''
def Outer():
    def inner():
        print("In inner function")
    print("In Outer functions")
    return inner
retObj=Outer()
retObj()
'''
'''
def Outer(x,y):
    def inner(a,b):
        print("In Inner functions")
        #print(a+b)
        return a+b
    print("In outer functions")
    print(x+y)
    return inner
retValue=Outer(50,50)
inret=retValue(100,100)

print(inret)

'''
'''
def Outer():
    def inner1():
        print("In Inner 1 ")
    def inner2():
        print("In inner 2 ")
    print("In Outer ")
    return inner1,inner2
retObj=Outer()
for i in retObj:
    i()
'''

'''
def Outer():
    def inner1(x,y):
        print("In inner 1")
        return x+y
    def inner2(a,b):
        print("In inner 2")
        return a+b
    print("In Outer ")
    return inner1,inner2
    #print("In Outer ")
inn1,inn2=Outer()
ret1=inn1(10,20)
ret2=inn2(3,4)
print(ret1+ret2)
print(inn1)
print(inn2)
'''

def Outer():
    def inner(x,y):
        print("inner ")
    return inner
    print("In Outer ")
retObj=Outer()
retObj(10,20)














