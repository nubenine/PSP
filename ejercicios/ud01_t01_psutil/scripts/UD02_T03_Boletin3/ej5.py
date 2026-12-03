import threading
import time
import random
from collections import deque

CAPACIDAD = 5
ELIMINAR = 2
bufer = deque(maxlen=CAPACIDAD)



lock_buffer = threading.Lock()

condicion_dos_piezas = threading.Condition(lock_buffer)

def ensamblador():
    for i in range(10):
        producto = f"Producto_{i+1}"
        with condicion_dos_piezas:
            while len(bufer) == CAPACIDAD:
                print("Lista de pedidos llena. Comenzando la fabricacion de los productos...")
                condicion_dos_piezas.wait()

            bufer.append(producto)
            
            condicion_dos_piezas.notify_all()
            

def empaquetador():
    
    with condicion_dos_piezas:
        while len(bufer) <2:
            condicion_dos_piezas.wait()
        for i in range(ELIMINAR):
            print(f"Se ha eliminado {bufer[i - (i-1)]}")
            bufer.remove(bufer[i- (i-1)])
            
        
        condicion_dos_piezas.notify()

#TODO Revisar
if __name__ == "__main__":
    #  [threading.Thread(target=cliente, args=(i, )) for i in range(8)]
    ensamblado = threading.Thread(target=ensamblador)
    empaquetacion = threading.Thread(target=empaquetador)

    ensamblado.start()
    empaquetacion.start()

    ensamblado.join()
    empaquetacion.join()