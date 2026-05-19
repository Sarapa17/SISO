
from _setpath import addPath 
addPath("../../Datagramas")      # Llama a la función para agregar el directorio de interes al path
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 

import os
import sys
from datagram_modules import Datagrama as dgram , MPDU as MPDU

q_pedidos: str = "BarrQ_pedidos"
q_espera: str = "BarrQ-espera"
yo="P"+str(os.getpid())
print ("Comienza ",yo)
dg=dgram()
mpdu=MPDU("mult",yo)
dg.send_to(q_pedidos,mpdu)
print (f"enviado {mpdu}")
