from filo_modules import pensar, comer, tomar_tenedores, soltar_tenedores
import sys                           # Importa el módulo sys para acceder a los argumentos de la línea de comandos
import time                          # Importa el módulo time para usar funciones relacionadas con el tiempo
from _redisconnect import redisconnect  # Importa la función redisconnect desde el módulo _redisconnect
r = redisconnect()                   # Establece la conexión con Redis y la guarda en la variable r

numero = int(sys.argv[1])            # Obtiene el ID del filósofo desde los argumentos 
izq = f"tenedor_{numero}"            # Define el nombre del tenedor izquierdo según el número del filósofo
der = f"tenedor_{(numero + 1) % 5}"  # Define el nombre del tenedor derecho (el siguiente en la mesa)

while r.exists("filosofos_activo"):  # Mientras exista la clave "filosofos_activo" en Redis (el programa sigue activo)
    pensar(numero)                   # El filósofo piensa
    tomar_tenedores(numero, izq, der)# El filósofo intenta tomar ambos tenedores
    comer(numero)                       # El filósofo come
    soltar_tenedores(numero, izq, der)  # El filósofo suelta ambos tenedores
    time.sleep(1)                       # Espera 1 segundo antes de repetir el ciclo
    
# Claves utilizadas para la sincronización en Redis:
# - "filosofos_activo": Esta clave indica si el sistema de filósofos está activo. 
#                       Si existe, los procesos siguen ejecutándose.
# - "tenedor_X": Donde X es el número del tenedor (por ejemplo, "tenedor_0", "tenedor_1", etc.).
#                Cada tenedor es representado por una clave en Redis, y los filósofos
#                intentan adquirir (bloquear) estas claves para sincronizar el acceso 
#                a los recursos compartidos (tenedores).

