import threading
import time

evento = threading.Event()


def corredor(nombre):
    
    print(f"El corredor {nombre} está en sus marcas...")
    evento.wait()
    time.sleep(0.2)
    print(f"{nombre} arranca!")

def juez():
    print("On your marks...")
    time.sleep(1)
    print("Ready...")
    time.sleep(1)
    print("Set...")
    time.sleep(3)
    print("Go!")
    evento.set()

if __name__ =="__main__":
    corredor1 = threading.Thread(target=corredor, args=("NiggaOne", ))
    corredor2 = threading.Thread(target=corredor, args=("NiggaTwo", ))
    corredor3 = threading.Thread(target=corredor, args=("NiggaThree", ))
    corredor4 = threading.Thread(target=corredor, args=("NiggaFour", ))
    corredor5 = threading.Thread(target=corredor, args=("NiggaFive", ))

    hilos = [corredor1, corredor2, corredor3, corredor4, corredor5]

    for h in hilos: 
        time.sleep(1)
        h.start()

    time.sleep(1)
    juez()

    for h in hilos: h.join()
    
    

    