import redis

r = redis.Redis(host="localhost", port=6379, decode_responses=True)

mensaje1 = r.brpop("ColaDePrueba")
print(f"Recibido: {mensaje1}")

mensaje2 = r.brpop("ColaDePrueba")
print(f"Recibido: {mensaje2}")

r.close()   