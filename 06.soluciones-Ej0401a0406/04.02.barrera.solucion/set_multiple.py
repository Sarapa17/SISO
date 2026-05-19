

from _redisconnect import redisconnect # Importa la función redisconnect desde el módulo _redisconnect
r = redisconnect()                     # Establece la conexión con Redis y la guarda en la variable r

r.set("barrera_multip", "1")           # Establece la clave "barrera_multip" con el valor "1" en Redis
print("[set_multiple] Modo múltiple activado.")  # Imprime un mensaje indicando que el modo múltiple está activado
