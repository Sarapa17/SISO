import sys
##sys.path.append('../../Datagramas')
from _setpath import addPath 
addPath("../../Datagramas") 

import datagram_modules as dg
from datagram_modules import MPDU

class Filosofo:
    """
    Representa a un filósofo en el problema de los filósofos comensales.
    Atributos:
        id (int): Identificador único del filósofo.
        nombre (str): Nombre del filósofo basado en su identificador.
        datagrama (Datagrama): Objeto para la comunicación con el controlador.
    Métodos:
        __init__(id_filo: int):
            Inicializa un nuevo filósofo con un identificador único.
        pensar():
            Simula el acto de pensar del filósofo, mostrando un mensaje en la consola.
        comer():
            Simula el acto de comer del filósofo. Solicita los tenedores al controlador,
            espera la respuesta, y luego libera los tenedores al terminar de comer.
    """
    def __init__(self, id_filo: int):
        # Inicializa el identificador único del filósofo.
        self.id = id_filo
        # Asigna un nombre al filósofo basado en su identificador.
        self.nombre = f"filo{self.id}"
        # Crea un objeto Datagrama para la comunicación con el controlador.
        self.datagrama = dg.Datagrama()

    def pensar(self):
        # Muestra un mensaje indicando que el filósofo está pensando.
        print(f"{self.nombre} está pensando...")
    
    def comer(self):
        # Muestra un mensaje indicando que el filósofo tiene hambre.
        print(f"{self.nombre} hambriento")
        # Muestra un mensaje indicando que el filósofo solicita los tenedores.
        print(f"{self.nombre} solicita los tenedores.")
        # Envía un mensaje al controlador solicitando los tenedores.
        self.datagrama.send_to("controlador", MPDU(
            hdr="solicitud", sdu=str(self.id)))

        # Espera una respuesta del controlador.
        respuesta = self.datagrama.receive_from(self.nombre)
        # Verifica si la respuesta es válida y si el encabezado indica permiso.
        if respuesta and respuesta.hdr == "permiso":
            # Simula el acto de comer y espera que el usuario presione Enter para continuar.
            input(f"{self.nombre} está comiendo... Enter para Pensar")
            # Envía un mensaje al controlador indicando que libera los tenedores.
            self.datagrama.send_to("controlador", MPDU(
                hdr="liberar", sdu=str(self.id)))
            # Muestra un mensaje indicando que el filósofo terminó de comer y liberó los tenedores.
            print(f"{self.nombre} terminó de comer y libero los tenedores.")
