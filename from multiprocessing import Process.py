from multiprocessing import Process
import os

def tarea(numero, mensaje):
    print(f"[Proceso {numero}] ID: {os.getpid()} -> {mensaje}")

if __name__ == "__main__":
    procesos = []
    mensajes = [
        "Iniciando cálculo intensivo",
        "Procesando datos de entrada",
        "Simulando tarea concurrente",
        "Generando resultados parciales",
        "Finalizando ejecución"
    ]

    # Crear y lanzar 5 procesos
    for i in range(5):
        p = Process(target=tarea, args=(i+1, mensajes[i]))
        procesos.append(p)
        p.start()

    # Esperar a que todos los procesos terminen
    for p in procesos:
        p.join()

    print("\n✅ Todos los procesos han finalizado correctamente.")

