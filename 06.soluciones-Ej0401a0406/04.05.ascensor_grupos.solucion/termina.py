# Importa la función redis_connect desde el módulo _redisconnect
from _redisconnect import redis_connect

# Establece la conexión con el servidor Redis
r = redis_connect()
# Elimina la clave "ascensor_grupo" de Redis
r.delete("ascensor_grupo")
# Elimina la clave "ascensor_viajando" de Redis
r.delete("ascensor_viajando")
# Imprime un mensaje indicando que el estado del ascensor ha sido reiniciado
print("[Termina] Estado del ascensor reiniciado.")

# Descripción de las claves utilizadas en Redis:
# "ascensor_grupo": Esta clave se utiliza para almacenar información 
#                   sobre los grupos de personas que están esperando el 
#                   ascensor o que van a utilizarlo. Permite coordinar 
#                   el acceso y la gestión de los grupos en el sistema.
# "ascensor_viajando": Esta clave indica si el ascensor está actualmente 
#                      en movimiento o viajando entre pisos. Sirve para 
#                      sincronizar el estado del ascensor y evitar conflictos 
#                      entre solicitudes concurrentes.