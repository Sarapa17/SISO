import sys
##sys.path.append('../Datagramas')
from _setpath import addPath 
addPath("../../Datagramas") 
import datagram_modules as dg

def der(x: int) -> int:
    return (x + 1) % 5

def izq(x: int) -> int:
    return (x - 1) % 5

class Controlador:
    """
    Clase que representa el controlador para el problema de los filósofos comensales.

    Atributos:
        datagrama (Datagrama): Instancia para manejar la comunicación.
        tenedores (list[bool]): Lista que indica si cada tenedor está libre (True) u ocupado (False).
        estados_filosofos (list[str]): Lista que indica el estado de cada filósofo ("pensando" o "comiendo").
        filosofos_esperando (list[int]): Lista de identificadores de los filósofos que están esperando para comer.

    Métodos:
        mostrar_estado():
            Muestra el estado actual de los filósofos y los tenedores.

        puede_comer(id_filo):
            Verifica si un filósofo puede comer, es decir, si ambos tenedores están libres.

        asignar_tenedores(id_filo):
            Asigna los tenedores al filósofo especificado y actualiza su estado a "comiendo".

        liberar_tenedores(id_filo):
            Libera los tenedores del filósofo especificado, actualiza su estado a "pensando" 
            y permite que otros filósofos en espera puedan comer si es posible.
    """
    def __init__(self):
        # Inicializa el controlador con los atributos necesarios.
        self.datagrama = dg.Datagrama()               # Instancia para manejar la comunicación.
        self.tenedores = [True] * 5                   # Lista que indica que todos los tenedores están libres.
        self.estados_filosofos = ["pensando"] * 5     # Todos los filósofos comienzan pensando.
        self.filosofos_esperando = []                 # Lista vacía para los filósofos que esperan para comer.

    def mostrar_estado(self):
        # Muestra el estado actual de los filósofos y los tenedores.
        print("\nEstado actual:")
        for i in range(5):                            # Itera sobre los 5 filósofos.
            estado = self.estados_filosofos[i]        # Obtiene el estado del filósofo actual.
            tenedor_izq = "Libre" if self.tenedores[i] else "Ocupado"          # Estado del tenedor izquierdo.
            tenedor_der = "Libre" if self.tenedores[(i+1) % 5] else "Ocupado"  # Estado del tenedor derecho.
            print(
                f"Filósofo {i}: {estado} | Tenedores: Izq-{tenedor_izq}, Der-{tenedor_der}")  # Imprime el estado.

    def puede_comer(self, id_filo):
        # Verifica si un filósofo puede comer (ambos tenedores deben estar libres).
        return self.tenedores[id_filo] and self.tenedores[der(id_filo)]

    def asignar_tenedores(self, id_filo):
        # Asigna los tenedores al filósofo especificado y actualiza su estado a "comiendo".
        self.tenedores[id_filo] = False               # Marca el tenedor izquierdo como ocupado.
        self.tenedores[der(id_filo)] = False          # Marca el tenedor derecho como ocupado.
        self.estados_filosofos[id_filo] = "comiendo"  # Cambia el estado del filósofo a "comiendo".

    def liberar_tenedores(self, id_filo):
        # Libera los tenedores del filósofo especificado y actualiza su estado a "pensando".
        self.tenedores[id_filo] = True                # Marca el tenedor izquierdo como libre.
        self.tenedores[der(id_filo)] = True           # Marca el tenedor derecho como libre.
        self.estados_filosofos[id_filo] = "pensando"  # Cambia el estado del filósofo a "pensando".

        # Permite que otros filósofos en espera puedan comer si es posible.
        for filo in self.filosofos_esperando:          # Itera sobre los filósofos en espera.
            if self.puede_comer(filo):                 # Verifica si el filósofo puede comer.
                self.filosofos_esperando.remove(filo)  # Lo elimina de la lista de espera.
                self.asignar_tenedores(filo)           # Asigna los tenedores al filósofo.
                print(f"liberando filo {filo} ")       # Imprime un mensaje indicando que se liberó al filósofo.
                # Envía un mensaje al filósofo indicando que tiene permiso para comer.
                self.datagrama.send_to(f"filo{filo}", dg.MPDU(hdr="permiso"))
                break                                  # Sale del bucle después de asignar los tenedores.
