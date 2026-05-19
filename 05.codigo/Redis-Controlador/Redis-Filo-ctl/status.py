import sys                         # Importa el módulo sys, que permite interactuar con el sistema y manipular el entorno de ejecución.
from _setpath import addPath       # Importa la función `addPath` desde el módulo `_setpath`, que probablemente se utiliza para configurar rutas de búsqueda.
addPath("../../Datagramas")        # Llama a la función `addPath` para añadir el directorio relativo "../../Datagramas" al path de búsqueda de módulos.
import datagram_modules as dg      # Importa el módulo `datagram_modules` y lo asigna al alias `dg` para facilitar su uso.
from datagram_modules import MPDU  # Importa específicamente la clase `MPDU` desde el módulo `datagram_modules`.

datagrama = dg.Datagrama()         # Crea una instancia de la clase `Datagrama` del módulo `datagram_modules`.

datagrama.send_to("controlador", MPDU(hdr="status")) # Llama al método `send_to` del objeto `datagrama`, enviando un mensaje al destino "controlador" con un objeto `MPDU` que tiene un encabezado "status".
