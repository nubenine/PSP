import threading
import time

timer = threading.Event()

def trabajo_en_curso():
    for i in range(15):
        time.sleep(1)
        print(f"Tiempo transcurrido: {i + 1} segundos")

    timer.set()

def ejecutar_backup():
    timer.wait()
    print("Backup realizado!")

if __name__=="__main__":
    t = threading.Timer(15.0, trabajo_en_curso)
    backup = threading.Thread(target=ejecutar_backup)

    backup.start()
    t.start()

    backup.join()
    t.join()