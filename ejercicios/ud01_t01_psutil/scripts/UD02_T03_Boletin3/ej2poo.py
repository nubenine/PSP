import threading 
import time
import random

sem = threading.Semaphore(3)

class cliente(threading.Thread):
    def __init__(self, id_cliente):
        super().__init__()
        self.id_cliente = id_cliente
        

    def run(self):
        print(f"El cliente con id {self.id_cliente + 1} está esperando hueco para una cabina...")
        with sem:
            time.sleep(random.randint(2,5))
            print(f"El cliente con id {self.id_cliente + 1} ha encontrado cabina y ha entrado.")
            time.sleep(random.randint(2,5))
            print(f"El cliente con id {self.id_cliente + 1} ha salido de la cabina")

if __name__ =="__main__":
    hilos = [cliente(id_cliente=i) for i in range(8)]
    for hilo in hilos: hilo.start()
    for hilo in hilos: hilo.join()
    