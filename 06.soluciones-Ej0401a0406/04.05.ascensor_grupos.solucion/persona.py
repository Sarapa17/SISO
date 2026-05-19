from _redisconnect import redis_connect  # Importa la función para conectar a Redis
import sys                      # Importa el módulo sys para acceder a argumentos de línea de comandos
import time                     # Importa el módulo time para usar sleep

r = redis_connect()                 # Establece la conexión con Redis
grupo_key = "ascensor_grupo"        # Clave para la lista del grupo que espera el ascensor
viajando_key = "ascensor_viajando"  # Clave para la lista de personas viajando en el ascensor
MAX = 2                             # Número máximo de personas que pueden subir al ascensor
MIN = 2                             # Número mínimo de personas necesarias para que el ascensor suba

nombre = sys.argv[1] if len(sys.argv) > 1 else "PersonaX"  # Obtiene el nombre de la persona desde los argumentos o usa un valor por defecto

# Solicitar subir
r.rpush(grupo_key, nombre)         # Agrega el nombre de la persona a la lista del grupo en Redis
print(f"[{nombre}] Esperando el ascensor...")  # Muestra mensaje de espera

while True:                             # Bucle infinito hasta que se cumplan las condiciones para subir
    grupo = r.lrange(grupo_key, 0, -1)  # Obtiene la lista actual de personas esperando

    if nombre in grupo[:MAX] and len(grupo) >= MIN:  # Si la persona está entre los primeros MAX y hay al menos MIN personas
        print(f"[{nombre}] Subiendo al ascensor.")   # Mensaje de que sube al ascensor
        r.rpush(viajando_key, nombre)                # Agrega la persona a la lista de viajando
        time.sleep(15)                               # viaje  # Simula el tiempo de viaje en el ascensor

        if nombre == grupo[0]:                       # Si la persona es la primera del grupo
            # Limpiar grupo y viajando solo si fue el primero
            for _ in range(min(len(grupo), MAX)):    # Por cada persona que subió (hasta MAX)
                r.lpop(grupo_key)                    # Elimina una persona del grupo
                r.lpop(viajando_key)                 # Elimina una persona de la lista de viajando

        break                                        # Sale del bucle
    else:
        time.sleep(0.5)                              # Espera medio segundo antes de volver a comprobar

print(f"[{nombre}] Llegó al piso.")                  # Mensaje de llegada al piso
