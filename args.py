import threading
def greet(name,age):
    print("Hello:",name)
    print("this is age:",age)
    
t1=threading.Thread(target=greet,args=(name:="Aarav",age:=15,)) #
t1.start()
t1.join()


import threading
counter=0
def increase_counter():
    global counter
    for _ in range(100000):
        counter+=1
t1=threading.Thread(target=increase_counter)
t2=threading.Thread(target=increase_counter)

t1.start()
t1.join()
t2.start()
t2.join()

print("Counter:",counter)