from _redisconnect import redis_connect  # Importa la función para conectar con Redis
import sys                          # Importa el módulo sys para acceder a argumentos de línea de comandos
import time                         # Importa el módulo time para usar funciones de tiempo

r = redis_connect()                 # Establece la conexión con el servidor Redis

nombre = sys.argv[1] if len(sys.argv) > 1 else "ProyectoristaX"  # Obtiene el nombre del proyectorista desde los argumentos o usa uno por defecto
lector_key = "sala_lectura"          # Define la clave de Redis para la sala de lectura
proyector_key = "proyector_ocupado"  # Define la clave de Redis para el estado del proyector

while int(r.llen(lector_key)) > 0:   # Mientras haya lectores en la sala de lectura
    time.sleep(0.5)                  # Espera medio segundo antes de volver a comprobar

r.set(proyector_key, nombre)         # Marca el proyector como ocupado por este proyectorista en Redis
print(f"[{nombre}] Encendió el proyector.")  # Muestra mensaje de que el proyector está encendido
#time.sleep(15)                      # tiempo de proyección (comentado)
input(f"[{nombre}] Presione Enter para apagar el proyector.")  # Espera a que el usuario presione Enter para continuar
r.delete(proyector_key)             # Elimina la marca de proyector ocupado en Redis
print(f"[{nombre}] Apagó el proyector y salió.")  # Muestra mensaje de que el proyectorista terminó
