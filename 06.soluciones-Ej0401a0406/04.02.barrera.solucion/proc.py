
import time                             # Importa el módulo time para poder usar funciones de tiempo (como sleep)
import sys                              # Importa el módulo sys para acceder a argumentos de la línea de comandos

from _redisconnect import redisconnect  # Importa la función redisconnect desde el módulo _redisconnect
r = redisconnect()                      # Establece la conexión con Redis llamando a redisconnect()

# Obtiene el nombre del proceso desde los argumentos, o usa "ProcX" por defecto
# si se proporciona un argumento en la línea de comandos, lo usa como nombre del proceso
# de lo contrario, usa "ProcX"
nombre = sys.argv[1] if len(sys.argv) > 1 else "ProcX"  

# Sección antes de la barrera
print(f"[{nombre}] Ejecutando antes de la barrera...")  # Imprime mensaje indicando que está antes de la barrera
time.sleep(2)                                           # Espera 2 segundos simulando trabajo previo a la barrera

# Esperar en la barrera
r.rpush("BarrQ_pedidos", nombre)        # Añade el nombre del proceso a la cola "BarrQ_pedidos" en Redis
r.blpop("BarrQ_espera")                 # Espera (bloqueando) hasta que haya un elemento en la cola "BarrQ_espera" en Redis
print(f"[{nombre}] Cruzó la barrera y continúa...")     # Imprime mensaje indicando que ha cruzado la barrera
