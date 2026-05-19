# Importa la función redis_connect desde el módulo _redisconnect
from _redisconnect import redis_connect

# Establece la conexión con Redis
r = redis_connect()
# Obtiene la lista de personas en el grupo "ascensor_grupo" desde Redis
grupo = r.lrange("ascensor_grupo", 0, -1)
# Obtiene la lista de personas que están viajando en el ascensor desde Redis
viajando = r.lrange("ascensor_viajando", 0, -1)

# Imprime las personas que están esperando (en el grupo pero no viajando)
print("📋 Personas esperando:", [p for p in grupo if p not in viajando])
# Imprime las personas que están viajando en el ascensor
print("🚀 Personas viajando:", viajando)
