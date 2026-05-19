

# Importa la función redisconnect desde el módulo _redisconnect
from _redisconnect import redisconnect

# Establece la conexión con Redis llamando a redisconnect()
r = redisconnect()
r.delete("barrera_multip")         # Elimina la clave "barrera_multip" de Redis
r.delete("BarrQ_pedidos")          # Elimina la clave "BarrQ_pedidos" de Redis
r.delete("BarrQ_espera")           # Elimina la clave "BarrQ_espera" de Redis

# Imprime un mensaje indicando que las barreras han sido eliminadas de Redis
print("[Termina] Barreras eliminadas de Redis.")

# El sistema utiliza las siguientes claves en Redis para sincronizar los procesos:
# 1. "BarrQ_pedidos": Es una lista (cola) donde los procesos envían su solicitud 
#                     para participar en la barrera. El controlador espera aquí a 
#                     que lleguen los procesos.
# 2. "BarrQ_espera": Es una lista (cola) donde el controlador coloca los procesos 
#                    que ya pueden continuar, es decir, cuando se ha formado un 
#                    grupo de tamaño N.
# 3. "barrera_multip": Es una clave que indica si la barrera está en modo múltiple ("1") 
#                      o en modo único (cualquier otro valor o no definida). Si está 
#                      en modo único, el controlador termina después de liberar un grupo.

# Estas claves permiten coordinar la llegada de los procesos, su espera hasta que se
#    forme un grupo, y la liberación sincronizada de los mismos.
