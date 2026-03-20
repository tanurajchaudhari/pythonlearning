'''
def normalFun(*args):
    sumData=0;
    for i in args:
        sumData=sumData+i
    return sumData
print(normalFun(10,20,30,40))
'''
'''
def normalFun(**args):
    sumData=0
    for k,v in args.items():
        sumData=sumData+v
    return sumData
print(normalFun(x=10,y=20,z=30))
'''
'''
def decorFun(func):
    print("In decor function")
    def wrapper(*args):
        print("Starts wrapper")
        val=func(*args)
        print("End wrapper")
        return val
    return wrapper
@decorFun
def normalFun(x,y):
    print("In normal Fun")
    return x+y
#normalFun=decorFun(normalFun(10,20))
print(normalFun(10,20))
'''


#>>>>>>>>>>>>>>>>>>>>>decorator Chaining >>>>>>>>>>>>>>>>>
'''
def decorFun(func):
    def wrapper():
        print("Starts wrapper decorFun")
        func()
        print("Ends wrapper decprFun")
    return wrapper
def decorRun(func):
    def wrapper():
        print("Starts wrapper decorRun")
        func()
        print("Ends  wrapper decorRun")
    return wrapper
@decorFun
@decorRun
def normalFun():
    print("In normaFunction ")

#normalFun=decorFun(decorRun(normalFun))

normalFun()
'''
























