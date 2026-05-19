 
import time                             # Importa el módulo time para usar funciones de temporización
from _redisconnect import redisconnect  # Importa la función redisconnect desde el módulo _redisconnect
r = redisconnect()                      # Crea una conexión a Redis y la asigna a la variable r

def pensar(id):
    print(f"[Filósofo {id}] Pensando...")  # Muestra por pantalla que el filósofo está pensando
    time.sleep(2)                          # Espera 2 segundos simulando el tiempo de pensamiento

def comer(id):
    print(f"[Filósofo {id}] Comiendo...")  # Muestra por pantalla que el filósofo está comiendo
    time.sleep(2)                          # Espera 2 segundos simulando el tiempo de comer

def tomar_tenedores(id, izq, der):
    r.blpop(izq)                           # Bloquea y espera hasta que el tenedor izquierdo esté disponible
    print(f"[Filósofo {id}] Tomó {izq}")   # Informa que tomó el tenedor izquierdo
    r.blpop(der)                            # Bloquea y espera hasta que el tenedor derecho esté disponible
    print(f"[Filósofo {id}] Tomó {der}")   # Informa que tomó el tenedor derecho

def soltar_tenedores(id, izq, der):
    r.rpush(izq, "libre")                  # Libera el tenedor izquierdo en Redis
    r.rpush(der, "libre")                  # Libera el tenedor derecho en Redis
    print(f"[Filósofo {id}] Soltó {izq} y {der}")  # Informa que soltó ambos tenedores

'''
Claves  (izq y  der), corresponden a listas en Redis y 
                     el propósito: sincronizar el acceso a los recursos compartidos 
                     (tenedores) entre los procesos (filósofos), evitando condiciones
                     de carrera y garantizando exclusión mutua.
S
'''