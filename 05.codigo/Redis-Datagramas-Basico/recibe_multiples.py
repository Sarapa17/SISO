# Este script recibe un MPDU de una de las listas especificadas en la variable colas
# y lo imprime en la consola.
#
# El script utiliza la clase Datagrama para manejar la comunicación con Redis.
#
from _setpath import addPath 
addPath("../Datagramas") # Llama a la función para agregar el directorio de interes al path
from datagram_modules import Datagrama, MPDU

datagrama = Datagrama()

colas=["q_uno","q_dos", "q_tres"]

# Recepción de un MPDU
print(f"Recibiendo de una de las listas {colas}" )
lista, mpdu_recibido = datagrama.receive_from_multiple(colas)
print(f"recibido {mpdu_recibido} de la lista {lista}" )

