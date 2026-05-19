from _setpath import addPath 
addPath("../Datagramas") # Llama a la función para agregar el directorio de interes al path
from datagram_modules import Datagrama #, MPDU

datagrama = Datagrama()
cola="q_uno"
while True:
  sigo = input("Sigo? (S/n)")
  if sigo=="n":
    break
  mpdu=datagrama.receive_from(cola)
  print (f"recibido {mpdu} de la cola {cola}")
  if mpdu.hdr=="eof":
    break
if sigo.lower() != "n":
  print (f"recibido {mpdu} de la cola {cola}, finalizando")
else:
  print (f" terminado por el usuario.") 
