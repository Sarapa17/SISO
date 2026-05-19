import redis
import threading
import sys

r = redis.Redis(host="localhost", port=6379, decode_responses=True)

mi_nombre = sys.argv[1] if len(sys.argv) > 1 else "A"
otro = "B" if mi_nombre == "A" else "B"

mi_cola = f"cola_{mi_nombre}"
otra_cola = f"cola_{otro}"

def escuchar():
    while True:
        mensaje = r.blpop(mi_cola, timeout = 0)
        if mensaje:
            print(f"{otro}: {mensaje[1]}")
            
hilo = threading.Thread(target=escuchar, daemon=True)
hilo.start()
print(f"Chat de {mi_nombre} iniciado. Escribe tu mensaje: ")
while True:
    texto = input(f"{mi_nombre}: ")
    if not texto:
        break
    r.rpush(otra_cola, texto)
    
r.close()