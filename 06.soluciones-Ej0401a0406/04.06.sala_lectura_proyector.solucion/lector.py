from _redisconnect import redis_connect   # Importa la función para conectar con Redis
import sys                                # Importa el módulo sys para acceder a argumentos de la línea de comandos
import time                               # Importa el módulo time para usar funciones de tiempo

r = redis_connect()                       # Establece la conexión con el servidor Redis

nombre = sys.argv[1] if len(sys.argv) > 1 else "LectorX"  # Obtiene el nombre del lector desde los argumentos o usa "LectorX" por defecto
lector_key = "sala_lectura"                # Define la clave de la lista de lectores en Redis
proyector_key = "proyector_ocupado"        # Define la clave que indica si el proyector está ocupado

while r.exists(proyector_key):             # Mientras el proyector esté ocupado...
    time.sleep(0.5)                        # ...espera medio segundo antes de volver a comprobar

r.rpush(lector_key, nombre)                # Agrega el nombre del lector a la lista de la sala de lectura en Redis
print(f"[{nombre}] Ingresó a la sala de lectura.")  # Muestra mensaje de ingreso a la sala
#time.sleep(15)                            # tiempo de lectura (comentado, simula el tiempo de lectura)
input(f"[{nombre}] Presione Enter para salir de la sala de lectura.")  # Espera a que el usuario presione Enter para salir

r.lrem(lector_key, 0, nombre)              # Elimina el nombre del lector de la lista en Redis
print(f"[{nombre}] Salió de la sala de lectura.")  # Muestra mensaje de salida de la sala
