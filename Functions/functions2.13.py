# Name parameters 
'''
def compInfo(compName,empCount):
    print(compName,":",empCount)
compInfo("Microsoft ", 70000)
compInfo("Amazon ", 50000)
compInfo("Apple ", 40000)

compInfo(80000 , "Google")

compInfo(empCount=1000,compName="Meta")

'''

# passing multiple number of arguments to a function // var args 

'''
def fun(* argv):
    for i in argv:
        print(i)
fun(10,20,30,40,50)
'''

'''
def fun(x,y,*argv):
    print(x)
    print(y)
    print(argv)
fun(10,20,30,40)
'''
'''
def fun(x,y,*argv):
    print(x)
    print(y)
    print(argv)
fun(10,20)
'''
'''

def fun(*argv,x,y):
    print(x)
    print(y)
    print(argv)
fun(10,20)
'''
'''
def fun(*argv,x,y):
    print(x)
    print(y)
    print(argv)
fun(10,20,32,x=90,y=80)
'''
# variable  number of  keywaord arguments 
'''
def fun(a,b,**argv):
    print(a)
    print(b)
    print(argv)
    print(type(argv))
fun(x=10,y=20,z=30,a=100,b=99)
'''

'''
def fun(x,z,**argv):
    print(type(argv))
    print(argv)
fun(x=10,p=20,z=30)
'''

'''
def fun(**argv):
    for Key,Value in argv.items():
         
        print(Key,":",Value)

fun(x=10,p=20,z=30)
'''
'''
#Nested Functions  
def Outer():
    
    def inner1():
        print("In inner1 function")
    def inner2():
        print("In inner2 function")
    print("In outer function ")
    inner1()
    inner2()
Outer()
'''

'''
def fun(,*argv,**args):
    print(argv)
    print(args)
   

fun(10,20,x=200,y=30,z=4000)
'''
'''
def fun(*argv,x,y,**args):
    print(x)
    print(y)
    print(argv)
    print(args)
fun(10,20,x=67,y=78,p=90,q=56)
'''
'''
def fun(x,y,*argv,**args):
    print(x)
    print(y)
    print(argv)
    print(args)
fun(x=10,y=20,67,78,p=90,q=56)
#Error:- keyword arguments shoul be last  not first  or not writeen before positional args 
'''
