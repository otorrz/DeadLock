#Deadlock tratado
import threading
import time

lock1 = threading.Lock()
lock2 = threading.Lock()

def processo_seguro(nome):
    print(f"{nome} tentando adquirir lock1")
    lock1.acquire()
    print(f"{nome} adquiriu lock1")

    time.sleep(1)

    print(f"{nome} tentando adquirir lock2")
    lock2.acquire()
    print(f"{nome} adquiriu lock2")

    time.sleep(1)

    lock2.release()
    lock1.release()
    print(f"{nome} finalizou")

# Criando threads
t1 = threading.Thread(target=processo_seguro, args=("Processo 1",))
t2 = threading.Thread(target=processo_seguro, args=("Processo 2",))

t1.start()
t2.start()

t1.join()
t2.join()

#agora não há mais espera circular, logo não ocorre mais o deadlock 