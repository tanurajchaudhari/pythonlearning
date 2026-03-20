#code 1
'''
import threading
print("Start Code ")
def fun():
    print("In  Fun ")
print("MainThread")
fun()
'''
# code 2
'''
import sys
print(sys.modules)
'''
# code 3
'''
import threading
print("Start code")
def fun():
    print("In Fun")
print(threading.current_thread().name)
fun()
'''
#code 5
'''
import threading
print("Start code")
def fun():
    print("In Fun")
print(threading.current_thread().getName())
fun()
'''
#code 7
'''
import threading
print("One")
print("Two")
print("Three")

'''

#code 8

'''
import threading
print("One")
print("Two")
print("Three")
print(threading.current_thread().name)

'''

#code 9
'''
import threading
for x in range(1,10):
    print(x)
print(threading.current_thread().name)

'''
#code 10
'''
import threading
import os
for x in range(1,10):
    print(x)
print(os.getpid())  #pvm process id
print(threading.current_thread().name)
'''

#code 11
'''
import threading
def fun():
    print("In fun function")
    print(threading.current_thread().name)
def mun():
    print(" IM mun function")
    print(threading.current_thread().name)

print(threading.current_thread().name)
mun()
fun()
'''

#code 12
'''
import threading
def fun():
    print("In fun function")
    print(threading.current_thread().name)
def mun():
    print(" IM mun function")
    print(threading.current_thread().name)

print(threading.current_thread().name)
thread1=threading.Thread(target=fun)
thread2=threading.Thread(target=mun)
thread1.start()
thread2.start()
'''

#code 13
'''
import threading
def fun():
    print("In fun function")
    print(threading.current_thread().name)
    for i in range(11):
        print("In  fun ")
def mun():
    print(" IM mun function")
    print(threading.current_thread().name)
    for i in range(11):
        print("In mun")

print(threading.current_thread().name)
thread1=threading.Thread(target=fun)
thread2=threading.Thread(target=mun)
thread1.start()
thread2.start()
'''
#code 15
'''
import threading
def fun(x,y):
    print("In fun function")
    print(threading.current_thread().name)
    for i in range(11):
        print("In  fun ")
def mun():
    print(" IM mun function")
    print(threading.current_thread().name)
    for i in range(11):
        print("In mun")

print(threading.current_thread().name)
thread1=threading.Thread(target=fun)
thread2=threading.Thread(target=mun)
thread1.start()
thread2.start()
'''

#code 16
'''
import threading
def fun(x,y):
    print("In fun function")
    print(threading.current_thread().name)
    for i in range(11):
        print("In  fun ")
def mun():
    print(" IM mun function")
    print(threading.current_thread().name)
    for i in range(11):
        print("In mun")

print(threading.current_thread().name)
thread1=threading.Thread(target=gun)
thread2=threading.Thread(target=mun)
thread1.start()
thread2.start()
'''
#code 17
'''
import threading
def fun(x,y):
    print("In fun function")
    print(threading.current_thread().name)
    for i in range(11):
        print("In  fun ")
def mun():
    print(" IM mun function")
    print(threading.current_thread().name)
    for i in range(11):
        print("In mun")

print(threading.current_thread().name)
thread1=threading.Thread(target=fun)
thread2=threading.Thread(target=gun)
thread1.start()
thread2.start()
'''

#code 18
'''
import threading
def fun(x,y):
    print("In fun  function ")
    print(threading.current_thread().name)
    print(x)
    print(y)
def mun():
    print("In mun function ")
    print(threading.current_thread().name)
thread1=threading.Thread(target=fun,args=[10,20])
thread2=threading.Thread(target=mun)
thread1.start()
thread2.start()
'''
#code 20
'''
from threading import Thread
class MyThread(Thread):
    def run(self):
        print("In run method")
        print(Thread.getName())
t1=MyThread()
t1.start()
'''
#code 21
'''
import threading
class MyThread(threading.Thread):
    def run(self):
        print("In run method")
        print(threading.current_thread().getName())
print(threading.current_thread().getName())
t1=MyThread()
t1.start()
'''
#code 22
'''
import threading
class MyThread(threading.Thread):
    def __init__(self,x,y):
        threading.Thread.__init__(self)
        self.x=x
        self.y=y
    def run(self):
        print("In run method ")
        print(self.x)
        print(self.y)
        print(threading.current_thread().getName())

print(threading.current_thread().getName())
t1=MyThread(10,20)
t1.start()
'''

#code 23
'''
import threading
class MyThread():
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def display(self):
        print("In display method")
        print(self.x)
        print(self.y)
        print(threading.current_thread().getName())

print(threading.current_thread().getName())
obj1=MyThread(10,20)

t1=threading.Thread(target=obj1.display())
t1.start()
'''





