from _setpath import addPath 
addPath("../../Datagramas")      # Llama a la función para agregar el directorio de interes al path

import os                          # Importa el módulo os para interactuar con el sistema operativo
import sys                         # Importa el módulo sys para manipular el entorno de ejecución de Python
from datagram_modules import Datagrama, MPDU  # Importa las clases Datagrama y MPDU desde el módulo datagram_modules

q_pedidos: str = "BarrQ_pedidos"   # Define una variable de tipo string que representa el nombre de una cola de pedidos
yo = "P" + str(os.getpid())        # Crea un identificador único para el proceso actual usando su PID
print("Comienza ", yo)             # Imprime un mensaje indicando el inicio del proceso junto con su identificador

dg = Datagrama()                   # Crea una instancia de la clase Datagrama
mpdu = MPDU("stat", yo)            # Crea una instancia de la clase MPDU con el tipo "stat" y el identificador del proceso
dg.send_to(q_pedidos, mpdu)        # Envía el MPDU creado a la cola de pedidos utilizando el objeto Datagrama