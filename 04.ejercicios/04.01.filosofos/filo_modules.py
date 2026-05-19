import time
from _redisconnect import redisconnect
r = redisconnect()

def pensar(id):
    print(f"[Filósofo {id}] Pensando...")
    time.sleep(2)
    
def comer(id):
    print(f"[Filósofo {id}] Comiendo...")
    time.sleep(2)
    
def tomar_tenedores(id, izq, der):
    r.blpop(izq)
    print(f"[Filósofo {id}] Tomó {izq}")
    r.blpop(der)
    print(f"[Filósofo {id}] Tomó {der}")
    
def soltar_tenedores(id, izq, der):
    r.rpush(izq, "libre")
    r.rpush(der, "libre")
    print(f"[Filósofo {id}] Soltó {izq} y {der}")
