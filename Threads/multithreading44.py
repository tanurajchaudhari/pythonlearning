'''
from threading import *;
import time;
lockObj=Lock()
def infofriend(name,comp,sal):
    lockObj.acquire()
    print("In fucntion")
    time.sleep(2)
    print(current_thread().name," : ",name," ",comp," ",sal)
    lockObj.release()
t1=Thread(target=infofriend,args=("Kanha","Google",2.0))
t2=Thread(target=infofriend,args=("rahul","apple",3.0),daemon=True)
t3=Thread(target=infofriend,args=("karan","meta",4.0))
t1.start()
t2.start()
t3.start()
'''
'''
from threading import *;
runs=250
import time
lockObj=Lock()
def playerData(Pruns):
    global runs
    print("In PlayerData fucntion")
    lockObj.acquire()
    time.sleep(1)
    runs=runs+Pruns
    print(runs)
    lockObj.release()
    print(current_thread().name)
t1=Thread(target=playerData,args=[50],name="RohitSharma")
t2=Thread(target=playerData,args=[70],name="ViratKohli")
t1.start()
t2.start()
'''
'''
from threading import *;
runs=250
import time
lockObj=Lock()
def playerData(Pruns):
    global runs
    print("In PlayerData fucntion")
    for i in range(2):
        lockObj.acquire()
        time.sleep(1)
        runs=runs+Pruns
        print(runs)
        lockObj.release()
    print(current_thread().name)
t1=Thread(target=playerData,args=[50],name="RohitSharma")
t2=Thread(target=playerData,args=[70],name="ViratKohli")
t1.start()
t2.start()
'''
'''
from threading import *;
runs=250
import time
lockObj=Lock()
def playerData(Pruns):
    global runs
    print("In PlayerData fucntion")
    for i in range(2):
        lockObj.acquire()
        time.sleep(1)
        runs=runs+Pruns
        print(runs)
    lockObj.release()                #deadLock condition
    print(current_thread().name)
t1=Thread(target=playerData,args=[50],name="RohitSharma")
t2=Thread(target=playerData,args=[70],name="ViratKohli")
t1.start()
t2.start()
'''

#Rlock
'''
from threading import *;
runs=250
import time
lockObj=RLock()
def playerData(Pruns):
    global runs
    print("In PlayerData fucntion")
    for i in range(2):
        lockObj.acquire()
        time.sleep(1)
        runs=runs+Pruns
        print(runs)
    lockObj.release()               
    lockObj.release()               
    print(current_thread().name)
t1=Thread(target=playerData,args=[50],name="RohitSharma")
t2=Thread(target=playerData,args=[70],name="ViratKohli")
t1.start()
t2.start()
'''
'''
from threading import *;
runs=250
import time
lockObj=Semaphore(2)
def playerData(Pruns):
    global runs
    print("In PlayerData fucntion")
    for i in range(2):
        lockObj.acquire()
        time.sleep(1)
        runs=runs+Pruns
        print(runs)
        lockObj.release()
    
    print(current_thread().name)
t1=Thread(target=playerData,args=[50],name="RohitSharma")
t2=Thread(target=playerData,args=[70],name="ViratKohli")
t1.start()
t2.start()
'''






















