
# Importa la función redisconnect desde el módulo _redisconnect
from _redisconnect import redisconnect

# Establece la conexión con Redis llamando a redisconnect()
r = redisconnect()

# Imprime en pantalla la lista de espera obtenida de Redis (clave "BarrQ_espera")
print("Cola de espera:", r.lrange("BarrQ_espera", 0, -1))

# Imprime en pantalla la lista de pedidos obtenida de Redis (clave "BarrQ_pedidos")
print("Cola de pedidos:", r.lrange("BarrQ_pedidos", 0, -1))
