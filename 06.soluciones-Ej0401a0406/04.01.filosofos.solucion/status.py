# Importa la función redisconnect del módulo _redisconnect
from _redisconnect import redisconnect
# Establece la conexión con Redis y la guarda en la variable r
r = redisconnect()

# Imprime un encabezado indicando el estado de los tenedores
print("Estado de los tenedores:")
# Itera sobre los cinco tenedores (índices del 0 al 4)
for i in range(5):
    # Obtiene el contenido de la lista asociada al tenedor i desde Redis
    contenido = r.lrange(f"tenedor_{i}", 0, -1)
    # Si la lista está vacía, el tenedor está libre; si no, está ocupado
    estado = "libre" if contenido else "ocupado"
    # Imprime el estado del tenedor i
    print(f"tenedor_{i}: {estado}")
