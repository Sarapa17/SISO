 
from datagram_modules import Datagrama, MPDU
continuar=True
sigo=""
datagrama = Datagrama()
cola="q_uno"

while continuar:
  sigo = input("Sigo? (S/n)")
  if sigo=="n":
    continuar=False
  if continuar:
    mpdu=datagrama.receive_from(cola)
    print (f"recibido {mpdu} de la cola {cola}")
    if mpdu.hdr=="eof":  # type: ignore
      continuar=False                                     # type: ignore
    
if sigo.lower() != "n":
  print (f"recibido {mpdu} de la cola {cola}, finalizando") # type: ignore
else:
  print (f" terminado por el usuario.") 
