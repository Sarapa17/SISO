
import time
from _redisconnect import redisconnect
r = redisconnect()

r.delete("filosofos_activo")  # Elimina la variable de control
time.sleep(3)                 # Espera unos segundos para asegurar que se elimine
for i in range(5):
    r.delete(f"tenedor_{i}")  # Elimina los tenedores
print("Todos los tenedores fueron eliminados del sistema.")
