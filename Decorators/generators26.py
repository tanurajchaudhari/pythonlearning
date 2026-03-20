'''
def fun():
    x=10
    print(x)
    x=x+1
    print(x)
fun()
fun()
fun()
'''
'''
def fun():
    print("Start fun")
    yield 10
    yield 20
    yield 30
    print("End fun")


for i in fun():
    print(i)
'''
'''
def fun():
    print("Start fun")
    yield 10
    yield 20
    yield 30
    print("End fun")
ret =fun()
print(next(ret))
print(next(ret))
print(next(ret))
print(next(ret))
'''
'''
def fun(x,y):
    print("Start fun")
    while(x<=y):
        yield x
        x=x+1
    print("End fun")

for val in fun(1,10):
    print(val)

'''


