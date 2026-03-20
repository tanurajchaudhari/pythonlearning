'''
def outerfun():
    print("In outer function ")
    def innerfun1():
        print("In inner function 1")

    def innerfun2():
        print("In inn function 2")

    innerfun1()
    innerfun2()
outerfun()
'''

#>>>>>>>>>>>>>>>>PASSING FUNCTON AS A PARAMETER>>>>>>>>>>>>>>>>>>>>>>>>
'''
def run():
    print("In run")
def fun(x):
    print("In fun")
    x()
fun(run)
'''
'''
def gun():
    print("In gun")
def run(y):
    print("In run")
    y()
def fun(x):
    print("In fun")
    x()
fun(run(gun()))
'''


# >>>>>>>>>>>>>> decorator works like this>>>>>>>>>
'''
def decorFun(fun):
    def wrapper():
        print("Starts wrapper")
        fun()
        print("End Wrapper")
    return wrapper
def normalFun():
    print("Hello in normal function")
normalFun=decorFun(normalFun)
normalFun()

'''
# Actual use of decorator  



def decorFun(fun):
    def wrapper():
        print("Starts wrapper")
        fun()
        print("End Wrapper")
    return wrapper
@decorFun
def normalFun():
    print("Hello in normal function")
#normalFun=decorFun(normalFun)
normalFun()























