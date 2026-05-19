# Importa la función redis_connect desde el módulo _redisconnect
from _redisconnect import redis_connect

# Establece la conexión con el servidor Redis
r = redis_connect()

# Elimina la clave "sala_lectura" de Redis
r.delete("sala_lectura")

# Elimina la clave "proyector_ocupado" de Redis
r.delete("proyector_ocupado")

# Imprime un mensaje indicando que el estado ha sido eliminado
print("[Termina] Estado de la sala y el proyector eliminado.")


# Descripción de las claves utilizadas para la sincronización en Redis:
# - "sala_lectura": Esta clave representa el estado de la sala de lectura, 
#                   normalmente utilizada para controlar el acceso 
#                   concurrente de los procesos 
#                   que desean entrar o salir de la sala.
# - "proyector_ocupado": Esta clave indica si el proyector está siendo utilizado 
#                         o no, permitiendo la sincronización entre los procesos 
#                        que requieren acceso exclusivo al proyector.
#   