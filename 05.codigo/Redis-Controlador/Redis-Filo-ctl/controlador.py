#! /usr/bin/env python3
import sys
##sys.path.append('../../Datagramas')
from _setpath import addPath 
addPath("../../Datagramas") 

from datagram_modules import MPDU
import controlador_modules as ctlm


if __name__ == "__main__":
    ctl = ctlm.Controlador()
    while True:
        print ("Controlador esperando")
        mensaje = ctl.datagrama.receive_from("controlador")
        print (f"Recibido {mensaje}")
        if mensaje:
            match mensaje.hdr:
                case "status":
                    ctl.mostrar_estado()
                case "solicitud":
                    id_filo = int(mensaje.sdu)
                    print(f"filo {id_filo} quiere comer")
                    ctl.estados_filosofos[id_filo] = "hambriento"
                    if ctl.puede_comer(id_filo):
                        print(f"filo {id_filo} toma sus tenedores")
                        ctl.asignar_tenedores(id_filo)
                        ctl.datagrama.send_to(
                            f"filo{id_filo}", MPDU(hdr="permiso"))
                    else:
                        print(f"filo {id_filo} debe esperar")
                        ctl.filosofos_esperando.append(id_filo)
                case "liberar":
                    print(f"filo {id_filo} libera sus tenedores")
                    ctl.liberar_tenedores(int(mensaje.sdu))
                case "fin":
                    print("Finalizando controlador...")
                    break
    print("Controlador finalizado")