from _redisconnect import redis_connect
import sys
import time

r = redis_connect()            # Conexión a Redis
N = 5                          # Número total de vehículos
PLATAFORMA_MAX = 2             # Máximo de vehículos en la plataforma

nombre = int(sys.argv[1]) if len(sys.argv) > 1 else 0  # Número identificador del vehículo (por argumento)
vecino_izq = (nombre - 1) % N  # Índice del vecino izquierdo (circular)
vecino_der = (nombre + 1) % N  # Índice del vecino derecho (circular)
id_str = f"vehiculo_{nombre}"  # Nombre identificador en string

def vecinos_libres():
    # Verifica si los vecinos no están cargando
    return not r.exists(f"cargando_{vecino_izq}") and not r.exists(f"cargando_{vecino_der}")

def puede_subir_plataforma():
    # Verifica si hay espacio en la plataforma y los vecinos están libres
    return int(r.get("vehiculos_en_plataforma") or 0) < PLATAFORMA_MAX and vecinos_libres()

print(f"[{id_str}] Llega a la estación.")    # Mensaje de llegada

# Esperar para entrar a la plataforma
while not puede_subir_plataforma():
    time.sleep(0.5)                          # Espera medio segundo antes de volver a intentar

r.incr("vehiculos_en_plataforma")            # Incrementa el contador de vehículos en la plataforma
r.rpush("plataforma_queue", id_str)          # Agrega el vehículo a la cola de la plataforma
print(f"[{id_str}] Subió a la plataforma.")  # Mensaje de subida

# Esperar su turno en la plataforma
while r.lindex("plataforma_queue", 0) != id_str or r.exists("cargador_ocupado"):
    time.sleep(0.5)                          # Espera medio segundo antes de volver a intentar

# Cargar
r.set("cargador_ocupado", id_str)            # Marca el cargador como ocupado por este vehículo
r.set(f"cargando_{nombre}", "1")             # Marca que este vehículo está cargando
print(f"[{id_str}] Comienza a cargar.")      # Mensaje de inicio de carga
time.sleep(12)                               # Simula el tiempo de carga

# Terminar
r.delete(f"cargando_{nombre}")               # Elimina la marca de que este vehículo está cargando
r.delete("cargador_ocupado")                 # Libera el cargador
r.lpop("plataforma_queue")                   # Saca el vehículo de la cola de la plataforma
r.decr("vehiculos_en_plataforma")            # Decrementa el contador de vehículos en la plataforma
print(f"[{id_str}] Finalizó y se retiró.")   # Mensaje de finalización


#
#"vehiculos_en_plataforma": controla el acceso concurrente a la plataforma.
# "plataforma_queue": cola FIFO para gestionar el acceso a la plataforma.
# "cargador_ocupado": indica si el cargador está en uso.
# "cargando_{nombre}": indica si un vehículo específico está cargando.
# "vecinos_libres": verifica si los vehículos vecinos están libres para 
#                   cargar.
# "puede_subir_plataforma": verifica si el vehículo puede subir a la 
#                           plataforma.

 
