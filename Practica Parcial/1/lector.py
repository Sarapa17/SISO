import redis

r = redis.Redis(host="localhost", port=6379, decode_responses=True)

valor = r.get("recurso")
print(f"Valor obtenido de 'recurso': {valor}")
r.close()