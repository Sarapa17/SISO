from _setpath import addPath         # Importa la función `addPath` desde el módulo `_setpath`.
addPath("../../Datagramas")          # Llama a la función `addPath` para agregar el directorio relativo `../../Datagramas` al path de búsqueda de módulos.

import os                            # Importa el módulo `os` para interactuar con el sistema operativo.
import sys                           # Importa el módulo `sys` para manipular variables y funciones del intérprete de Python.

from datagram_modules import Datagrama as dgram , MPDU as MPDU
# Importa las clases `Datagrama` y `MPDU` desde el módulo `datagram_modules`. 
# Renombra `Datagrama` como `dgram` para facilitar su uso.

q_pedidos: str = "BarrQ_pedidos"     # Define una variable `q_pedidos` que representa el nombre de una cola de pedidos.
q_espera: str = "BarrQ-espera"       # Define una variable `q_espera` que representa el nombre de una cola de espera.
yo="P"+str(os.getpid())              # Crea una variable `yo` que identifica el proceso actual con un prefijo "P" seguido del ID del proceso.
print ("Comienza ",yo)               # Imprime un mensaje indicando que el proceso ha comenzado, junto con su identificador.
dg=dgram()                           # Crea una instancia de la clase `Datagrama`.
mpdu=MPDU("entra",yo)                # Crea un objeto `MPDU` con el mensaje "entra" y el identificador del proceso actual.
dg.send_to(q_pedidos,mpdu)           # Envía el objeto `mpdu` a la cola de pedidos (`q_pedidos`) utilizando el método `send_to`.
rta=dg.receive_from(q_espera)        # Recibe un mensaje desde la cola de espera (`q_espera`) utilizando el método `receive_from` y lo almacena en `rta`.
a=input("En la SC ... enter para salir") # Pausa la ejecución del programa hasta que el usuario presione Enter.
mpdu=MPDU("sale",yo)                 # Crea un nuevo objeto `MPDU` con el mensaje "sale" y el identificador del proceso actual.
dg.send_to(q_pedidos,mpdu)           # Envía el objeto `mpdu` a la cola de pedidos (`q_pedidos`) indicando que el proceso está saliendo.
print (yo,"termina.")                # Imprime un mensaje indicando que el proceso ha terminado, junto con su identificador.