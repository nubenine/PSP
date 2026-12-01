#IMPORTANTE TODO: ENTENDER EL EJERCICIO


import threading
import time
import random
from collections import deque

# Configuración del Búfer
CAPACIDAD = 5
buffer_compartido = deque(maxlen=CAPACIDAD)

# Mecanismos de Sincronización
# El candado de exclusión mutua
lock_buffer = threading.Lock() 

# Condiciones asociadas al mismo candado (lock_buffer)   
condicion_vacio = threading.Condition(lock_buffer) # Espera por datos (Consumidor)
condicion_lleno = threading.Condition(lock_buffer) # Espera por espacio (Productor)

def productor_doble_c():
    for i in range(1, 15):
        time.sleep(random.uniform(0.1, 0.5))
        elemento = f"Dato_{i}"
        
        # El 'with' adquiere el lock_buffer compartido
        with condicion_lleno: 
            # 1. Esperar si el búfer está lleno
            while len(buffer_compartido) == CAPACIDAD:
                print(f"[Prod] Buffer lleno ({CAPACIDAD}/{CAPACIDAD}). Esperando espacio...")
                condicion_lleno.wait() # Espera en condicion_lleno
                
            # 2. Producir
            buffer_compartido.append(elemento)
            print(f"[Prod] Producido: {elemento}. Tamaño: {len(buffer_compartido)}")
            
            # 3. Notificar a los consumidores (condicion_vacio) que hay datos
            # Usamos notify() porque solo se produce un elemento/se necesita despertar un consumidor
            condicion_vacio.notify() 

def consumidor_doble_c(id_cons):
    while True:
        time.sleep(random.uniform(0.5, 1.5))

        # El 'with' adquiere el lock_buffer compartido
        with condicion_vacio:
            # 1. Esperar si el búfer está vacío
            while not buffer_compartido:
                print(f"[Cons {id_cons}] Buffer vacío. Esperando datos...")
                condicion_vacio.wait() # Espera en condicion_vacio
            
            # 2. Consumir
            elemento = buffer_compartido.popleft()
            print(f"[Cons {id_cons}] Consumido: {elemento}. Tamaño: {len(buffer_compartido)}")
            
            # 3. Notificar a los productores (condicion_lleno) que hay un hueco
            # Usamos notify() porque solo se libera un espacio/se necesita despertar un productor
            condicion_lleno.notify() 

if __name__ == "__main__":
    h_prod = threading.Thread(target=productor_doble_c, name="Prod")
    h_cons1 = threading.Thread(target=consumidor_doble_c, args=(1,), name="Cons1")
    h_cons2 = threading.Thread(target=consumidor_doble_c, args=(2,), name="Cons2")

    # Iniciar
    h_prod.start()
    h_cons1.start()
    h_cons2.start()
    
    h_prod.join()
    h_cons1.join()
    h_cons2.join()
