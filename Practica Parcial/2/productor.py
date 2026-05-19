import redis
import sys
import time

r = redis.Redis(host="localhost", port=6379, decode_responses=True)

nombre = sys.argv[1] if len(sys.argv) > 1 else "Prod"

for i in range(5):
    msg = f"[{nombre}] Mensaje {i}"
    r.rpush("Tareas",msg)
    print(f"Enviado: {msg}")
    time.sleep(1)

r.close()