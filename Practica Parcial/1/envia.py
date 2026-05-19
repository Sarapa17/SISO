import redis

r = redis.Redis(host="localhost", port=6379, decode_responses=True)

mensaje1 = "Mensaje de prueba"
r.lpush("ColaDePrueba", mensaje1)
print(f"Enviado {mensaje1}")

mensaje2 = "Otro mensaje de prueba"
r.rpush("ColaDePrueba", mensaje2)
print(f"Enviado {mensaje2}")



r.close()