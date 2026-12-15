import time
def task1():
    print("task 1 is started")
    time.sleep(1)
    print("task is completed")
def task2():
    print("task 2 is started")
    time.sleep(2)
    print("task is completed")
task1()
task2()

#creating a thread
import threading
import time
def greet():
    print("Hello")
    time.sleep(2)
def greet1():
    print("Hello1")
t1=threading.Thread(target=greet)
t2=threading.Thread(target=greet1)
t1.start()
t2.start()

#creating a thread
import threading
import time
def greet():
    print("Hello")
    time.sleep(2)
def greet1():
    print("Hello1")
    time.sleep(5)
t1=threading.Thread(target=greet)
t2=threading.Thread(target=greet1)
t1.start()
t1.join()# join use karto karn jo paryant apan t1 ch execution hott nahi to paryant dusra run nahi hoila pahije 
t2.start()
print("main program ")
# 2 thread mi lavlet ani ek by default chalto

