import threading
import time
import random

sem = threading.Semaphore(3)

def cliente(id_cliente):
    print(f"El cliente con id {id_cliente + 1} está esperando hueco para una cabina...")
    with sem:
        print(f"El cliente con id {id_cliente + 1} ha encontrado cabina y ha entrado.")
        time.sleep(random.randint(2,5))
        print(f"El cliente con id {id_cliente + 1} ha salido de la cabina")

if __name__=="__main__":
    hilos = [threading.Thread(target=cliente, args=(i, )) for i in range(8)]
    for h in hilos: h.start()
    for h in hilos: h.join()