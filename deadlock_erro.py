#deadlock 
import threading
import time

# Dois locks (recursos compartilhados)
lock1 = threading.Lock()
lock2 = threading.Lock()

def processo1():
    print("Processo 1 tentando adquirir lock1")
    lock1.acquire()
    print("Processo 1 adquiriu lock1")

    time.sleep(1)

    print("Processo 1 tentando adquirir lock2")
    lock2.acquire()  # 🔥 pode causar deadlock
    print("Processo 1 adquiriu lock2")

    lock2.release()
    lock1.release()

def processo2():
    print("Processo 2 tentando adquirir lock2")
    lock2.acquire()
    print("Processo 2 adquiriu lock2")

    time.sleep(1)

    print("Processo 2 tentando adquirir lock1")
    lock1.acquire()  # 🔥 causa deadlock
    print("Processo 2 adquiriu lock1")

    lock1.release()
    lock2.release()

# Criando threads
t1 = threading.Thread(target=processo1)
t2 = threading.Thread(target=processo2)

t1.start()
t2.start()

t1.join()
t2.join()

# como cada recurso espera o outro liberar para pegar a outra informaçõa ocorre um deadlock 
#Exclusão mútua → só 1 thread usa o recurso
#Retenção e espera → segura um recurso e espera outro
#Não preempção → não pode “tirar” o recurso da thread
#Espera circular → thread A espera B, e B espera A

