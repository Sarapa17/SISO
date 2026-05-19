# Importa la función redis_connect desde el módulo _redisconnect
from _redisconnect import redis_connect

# Establece la conexión con el servidor Redis
r = redis_connect()

# Obtiene la lista de lectores en la sala desde la clave "sala_lectura"
lectores = r.lrange("sala_lectura", 0, -1)

# Obtiene el estado del proyector desde la clave "proyector_ocupado"
proyector = r.get("proyector_ocupado")

# Imprime la lista de lectores en la sala
print("📚 Lectores en sala:", lectores)

# Imprime quién está usando el proyector, o "libre" si no está ocupado
print("🎥 Proyector en uso por:", proyector if proyector else "libre")
