import time
from contextlib import contextmanager

@contextmanager
def temporizador():
    inicio = time.time()
    print("⏱️ Iniciando temporizador...")
    try:
        print("Estoy dentro (del with) del temporizador")# aquí se ejecuta el bloque dentro del `with`
        yield  
    finally:
        fin = time.time()
        duracion = fin - inicio
        print(f"⏱️ Finalizado. Duración: {duracion:.4f} segundos")


with temporizador():
    for _ in range(1000000):
        pass  # Simula una tarea que lleva tiempo

# EXPLICACIÓN DEL CÓDIGO:
# 
# 1. Se importa el módulo 'time' para medir tiempo y 'contextmanager' de contextlib.
#
# 2. Se define un gestor de contexto (@contextmanager) llamado 'temporizador()' que:
#    - Guarda el tiempo inicial con time.time()
#    - Imprime un mensaje de inicio
#    - Usa 'yield' para entregar el control al bloque 'with'
#    - En el bloque 'finally' se calcula y imprime el tiempo total de ejecución
#
# 3. El bloque 'with temporizador():' ejecuta el código dentro del contexto,
#    midiendo automáticamente cuánto tiempo tarda en ejecutarse.
#
# 4. El bucle 'for _ in range(1000000):' itera 1 millón de veces sin hacer nada,
#    simulando una tarea que consume tiempo.
#
# 5. El gestor de contexto mide automáticamente cuántos segundos tardó en completarse
#    todo el bloque y lo imprime al final.


    