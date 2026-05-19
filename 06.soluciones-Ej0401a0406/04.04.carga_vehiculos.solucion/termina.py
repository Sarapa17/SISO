# Importa la función redis_connect desde el módulo _redisconnect
from _redisconnect import redis_connect

# Establece la conexión con el servidor Redis
r = redis_connect()
# Elimina la clave "vehiculos_en_plataforma" de Redis
r.delete("vehiculos_en_plataforma")
# Elimina la clave "cargador_ocupado" de Redis
r.delete("cargador_ocupado")
# Elimina la clave "plataforma_queue" de Redis
r.delete("plataforma_queue")
# Elimina las claves "cargando_0" a "cargando_4" de Redis
for i in range(5):
    r.delete(f"cargando_{i}")
# Imprime un mensaje indicando que el estado del sistema ha sido eliminado
print("[Termina] Estado del sistema eliminado.")

