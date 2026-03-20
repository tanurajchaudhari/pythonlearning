#code 1
'''
import threading
print("Hello")
print(threading.current_thread().name)
'''
#code 2
'''
import threading
from threading import Thread
def display():
    print("In display")
    print(threading.current_thread().name)
print("Start code ")
t1=Thread(target=display)
t1.start()
print("End Code")
''' 

#code 3
'''
import threading
print("start code ")
print(threading.current_thread())
'''
#code 4
'''
import threading
print("start code ")
print(threading.current_thread())
print(threading.current_thread().name)
print(threading.current_thread().ident)
'''
#code 5
'''
import threading
from threading import Thread
def display():
    print("In display")
    print(threading.current_thread().name)
print("Start Code ")
t1=Thread()
t1.start()
print("End Code")
'''
#code 6  
'''
import threading
from threading import Thread
def display():
    print("In display")
    print(threading.current_thread().name)
print("start code")
t1=Thread(target=None)
t1.start()
print("End code")
'''
#code 7
'''
import threading
from threading import Thread
class MyThread(Thread):
    def run(self):

        print("In run")
        print(threading.current_thread().name)
print("Main thread start")
t1=MyThread()
t1.start()
print("maim thread end")

'''
#code 8
'''
import threading
from threading import Thread
class Demo():
    def displayInfo(self):
        print("in displayInfo")
        print(threading.current_thread().name)
    def displayData(self):
        print("In displayData")
        print(threading.current_thread().name)
print("Main Thread Start ")
obj=Demo()
t1=Thread(target=obj.displayInfo)
t2=Thread(target=obj.displayData)
t1.start()
t2.start()
print("Main Thread End ")
'''
#code 9
'''
import threading
from threading import Thread
class Demo():
    def displayInfo(self):
        print("in displayInfo")
        print(threading.current_thread().name)
    def displayData(self):
        print("In displayData")
        print(threading.current_thread().name)
print("Main Thread Start ")
obj=Demo()
t1=Thread(target=obj.displayInfo)
t2=Thread(target=obj.displayData)
t1.name="c2w"
t2.name="BIC"
t1.start()
t2.start()
print("Main Thread End ")
'''

#code 10
'''
import threading
from threading import Thread
class Demo():
    def displayInfo(self):
        print("in displayInfo")
        print(threading.current_thread().name)
    def displayData(self):
        print("In displayData")
        print(threading.current_thread().name)
print("Main Thread Start ")
obj=Demo()
t1=Thread(target=obj.displayInfo)
t2=Thread(target=obj.displayData)
t1.setName("c2w")
t2.setName("BIC")
t1.start()
t2.start()
print("Main Thread End ")
'''

#code 11
'''
import threading
from threading import Thread
class Demo():
    def displayInfo(self):
        print("in displayInfo")
        print(t1.name)
        print(threading.current_thread().name)
    def displayData(self):
        print("In displayData")
        print(t2.name)
        print(threading.current_thread().name)
print("Main Thread Start ")
obj=Demo()
t1=Thread(target=obj.displayInfo)
t2=Thread(target=obj.displayData)
t1.name="c2w"
t2.name="BIC"
t1.start()
t2.start()
print("Main Thread End ")
'''
#code 12
'''
import threading
from threading import Thread
class Demo():
    def displayInfo(self):
        print("in displayInfo")
        print(t1.name)
        print(threading.current_thread().name)
    def displayData(self):
        print("In displayData")
        print(t2.name)
        print(threading.current_thread().name)
print("Main Thread Start ")
obj=Demo()
t1=Thread(target=obj.displayInfo)
t2=Thread(target=obj.displayData)
t1.name="xyz"
t2.name="abc"
t1.start()
t2.start()
print("Main Thread End ")
'''
#code 13
'''
import threading
from threading import Thread
import time

class Demo():
    def displayInfo(self):
        time.sleep(5)
        print("in displayInfo")
        print(t1.name)
        print(threading.current_thread().name)
    def displayData(self):
        print("In displayData")
        print(t2.name)
        print(threading.current_thread().name)
print("Main Thread Start ")
obj=Demo()
t1=Thread(target=obj.displayInfo)
t2=Thread(target=obj.displayData)
t1.name="xyz"
t2.name="abc"
t1.start()
t2.start()
print("Main Thread End ")
'''
#code 14
'''
import threading
from threading import Thread
import time
class Demo():
    def displayInfo(self):
        print("in displayInfo")
        print(t1.name)
        print(threading.current_thread().name)
    def displayData(self):
        print("In displayData")
        print(t2.name)
        print(threading.current_thread().name)
print("Main Thread Start ")
obj=Demo()
t1=Thread(target=obj.displayInfo)
t2=Thread(target=obj.displayData)
t1.name="xyz"
t2.name="abc"
t1.start()
time.sleep(2)
t2.start()
print("Main Thread End ")
'''
#code 15
'''
#"_MainThread" class used to create the main thread
#"Thread"class is used to create the child threads
import threading 
from threading import Thread
print(type(threading.current_thread()))
t1=Thread()
print(type(t1))
'''
#code 16
'''
import threading
from threading import Thread
class Demo():
    def fun(self):
        print("In fun")
        print(threading.current_thread().name)
    def gun(self):
        
        print("In gun")
        print(threading.current_thread().name)
    
print("Main Thread")
obj1=Demo()
t1=Thread(target=obj1.fun)
t2=Thread(target=obj1.gun)
t1.start()
t2.start()
print("End Main")

'''
#code 17
'''
import threading
import time
from threading import Thread
class Demo():
    def fun(self):
        time.sleep(5)
        print("In fun")
        print(threading.current_thread().name)
    def gun(self):
        time.sleep(3)
        print("In gun")
        print(threading.current_thread().name)

print("Main Thread")
obj1=Demo()
t1=Thread(target=obj1.fun)
t2=Thread(target=obj1.gun)
t1.start()
t2.start()
print("End Main")
'''
#code 18
'''
import threading
import time
from threading import Thread
class Demo():
    def fun(self):
        time.sleep(10)
        print("In fun")
        print(threading.current_thread().name)
    def gun(self)import threading
        time.sleep(3)
        print("In gun")
        print(threading.current_thread().name)

print("Main Thread")
obj1=Demo()
t1=Thread(target=obj1.fun)
t2=Thread(target=obj1.gun)
t1.start()
t2.start()
print("End Main")
'''
#code 19
'''
import threading
import time
from threading import Thread
class Demo():
    def fun(self):
        time.sleep(10)
        print("In fun")
        print(threading.current_thread().name)
    def gun(self):
        time.sleep(3)
        print("In gun")
        print(threading.current_thread().name)

print("Main Thread")
obj1=Demo()
t1=Thread(target=obj1.fun,daemon=True)
t2=Thread(target=obj1.gun)
t1.start()
t2.start()
print("End Main")

'''
#code 20
import threading
import time
from threading import Thread
class Demo():
    def fun(self):
        time.sleep(10)
        print("In fun")
        print(threading.current_thread().name)
    def gun(self):
        time.sleep(3)
        print("In gun")
        print(threading.current_thread().name)

print("Main Thread")
obj1=Demo()
t1=Thread(target=obj1.fun,daemon=True)
t2=Thread(target=obj1.gun)
t1.start()
t2.start()
print("End Main")
t1.join()


