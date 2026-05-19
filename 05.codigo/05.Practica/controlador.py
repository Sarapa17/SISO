import sys
from _setpath import addPath 
addPath("../Datagramas")

from datagram_modules import Datagrama, MPDU

def main():
    dg = Datagrama()
    cola_alertas = "Alertas"
    
    print(f"Controlador iniciado. Esperando alertas...")
    
    try:
        while True:
            mensaje = dg.receive_from(cola_alertas)
            if mensaje:
                print(f"[{mensaje.hdr.sensor}] {mensaje.hdr.tipo}: {mensaje.sdu.valor}{mensaje.sdu.unidad} (UMBRAL: {mensaje.sdu.valor}{mensaje.sdu.unidad})" )
    except KeyboardInterrupt:
        print("\nControlador terminado.")

if __name__ == "__main__":
    main()