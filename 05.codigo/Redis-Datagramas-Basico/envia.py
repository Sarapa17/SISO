
import sys
from _setpath import addPath 
addPath("../Datagramas") 
from datagram_modules import Datagrama, MPDU


datagrama = Datagrama()
cola="q_uno"
if len(sys.argv) > 1:
    cola = sys.argv[1]

while True:
  try:
    mensaje = input("Mensaje: ")
  except EOFError:
    print("\nEOF recibido.")
    break
  mpdu = MPDU(hdr="data", sdu=mensaje)
  datagrama.send_to(cola, mpdu)
  print (f"Enviado {mpdu} a la cola {cola}")
mpdu = MPDU ("eof","")
datagrama.send_to(cola, mpdu)
print (f"Enviado {mpdu} a la cola {cola}")
