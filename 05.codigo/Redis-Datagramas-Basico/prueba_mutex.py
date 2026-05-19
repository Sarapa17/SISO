import sys
from _setpath import addPath 
addPath("../Datagramas") # Llama a la función para agregar el directorio de interes al path

from datagram_modules import Mutex
mutex=Mutex() 
with mutex:              # ENTRA a la seccion crítica (SC)
  print ("en la SC ...")
  res=input("Enter para continuar")
  # luego del enter crea la clave mutex  
                         # SALE a la seccion crítica (SC)
print (f"saliendo SC")
borrar=input("Enter para seguir, d para borrar mutex ")
if borrar=="d":
    mutex.remove()
    