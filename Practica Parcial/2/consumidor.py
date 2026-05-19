import redis

r = redis.Redis(host="localhost", port=6379, decode_responses=True)

print("Esperando tareas...")

while True:
    resultado = r.blpop("Tareas", timeout=0)
    if resultado:
        _, msg = resultado
        print(f"Recibido: {msg}")