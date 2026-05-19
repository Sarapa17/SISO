from _redisconnect import redis_connect  # Importa la función para conectar a Redis

r = redis_connect()  # Establece la conexión con Redis

# Imprime la cantidad de lectores activos almacenados en Redis
print("Lectores activos:", r.get("contador_lectores"))

# Imprime si hay un escritor activo (valor almacenado en Redis)
print("Escritor activo:", r.get("escritor_activo"))

# Imprime la lista de escritores en espera (lista almacenada en Redis)
print("Escritores en espera:", r.lrange("escritor_espera", 0, -1))
