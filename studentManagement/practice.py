from threading import Thread
def task():
    print("thread is running")

t=Thread(taget=task)
t.start()
t.join()
