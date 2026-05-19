
import sys
from datagram_modules import Datagrama, MPDU
continuar=True
mensaje=""
datagrama = Datagrama()
cola="q_uno"
if len(sys.argv) > 1:
    cola = sys.argv[1]  

while continuar:
  try:
    mensaje = input("Mensaje: ")
  except EOFError:          # Se escribe ctrld+Z desde teclado
    print("\nEOF recibido.")
    continuar=False
  if continuar:
    mpdu = MPDU(hdr="data", sdu=mensaje)
    datagrama.send_to(cola, mpdu)
    print (f"Enviado {mpdu} a la cola {cola}")

mpdu = MPDU ("eof","")
datagrama.send_to(cola, mpdu)
print (f"Enviado {mpdu} a la cola {cola}")
