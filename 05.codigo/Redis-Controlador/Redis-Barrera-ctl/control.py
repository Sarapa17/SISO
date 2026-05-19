
from _setpath import addPath 
addPath("../../Datagramas")            # Llama a la función para agregar el directorio de interés al path

import sys  # Importa el módulo sys, que permite interactuar con el sistema y manipular el entorno de ejecución.
from datagram_modules import Datagrama as dgram, MPDU as MPDU  # Importa las clases `Datagrama` y `MPDU` desde el módulo `datagram_modules`.
from typing import Dict, Any           # Importa tipos para anotaciones de tipo.

# Definiciones globales
grupo: int = 2  # Número de procesos que pueden entrar a la barrera al mismo tiempo.
q_pedidos: str = "BarrQ_pedidos"       # Nombre de la cola de pedidos.
q_espera: str = "BarrQ-espera"         # Nombre de la cola de espera.
adentro: str = "adentro"               # Clave para el estado de procesos dentro de la barrera.
en_espera: str = "en_espera"           # Clave para el estado de procesos en espera.
multiple: str = "multiple"             # Clave para el estado de barrera múltiple.

# Estado inicial de la barrera
estado: Dict[str, Any] = {
  adentro: 0,                          # Número de procesos dentro de la barrera.
  en_espera: 0,                        # Número de procesos en espera.
  multiple: False                      # Indica si la barrera es múltiple.
}

dg = dgram()  # Instancia de la clase `Datagrama`.

# Variables para los comandos
C_ENTRA = "C_ENTRA"                    # Comando para entrar a la barrera.
C_SALE = "C_SALE"                      # Comando para salir de la barrera.
C_STAT = "C_STAT"                      # Comando para consultar el estado.
C_MULT = "C_MULT"                      # Comando para activar modo múltiple.
C_NOMULT = "C_NOMULT"                  # Comando para desactivar modo múltiple.

# Diccionario de comandos
COMANDOS = {
  C_ENTRA: "entra",                    # Mapeo del comando "entra".
  C_SALE: "sale",                      # Mapeo del comando "sale".
  C_STAT: "stat",                      # Mapeo del comando "stat".
  C_MULT: "mult",                      # Mapeo del comando "mult".
  C_NOMULT: "nomult",                  # Mapeo del comando "nomult".
}

# Función para manejar la entrada de un proceso
def entra_proc(nom: str) -> None:
  global estado
  print(f"{nom} a la cola de espera")  # Mensaje indicando que el proceso está en espera.
  estado[en_espera] += 1               # Incrementa el contador de procesos en espera.

# Función para manejar la salida de un proceso
def sale_proc(nom: str) -> None:
  global estado
  print(f"{nom} afuera de la SC")      # Mensaje indicando que el proceso salió de la sección crítica.
  estado[adentro] -= 1                 # Decrementa el contador de procesos dentro de la barrera.

# Función para verificar si hay lugar en la barrera
def hay_lugar() -> bool:
  return (
    estado[en_espera] >= grupo and     # Verifica si hay suficientes procesos en espera.
    ((estado[multiple]) or (estado[adentro] == 0))  # Verifica si la barrera es múltiple o está vacía.
  )

# Función para permitir el paso de un grupo de procesos
def pasa_grupo() -> None:
  global estado
  print(f"Entra un grupo")             # Mensaje indicando que un grupo entra.
  for i in range(grupo):               # Itera sobre el número de procesos que pueden entrar.
    estado[en_espera] -= 1             # Decrementa el contador de procesos en espera.
    estado[adentro] += 1               # Incrementa el contador de procesos dentro de la barrera.
    pasa = MPDU("Pasa", "")            # Crea un mensaje indicando que el proceso puede pasar.
    dg.send_to(q_espera, pasa)         # Envía el mensaje a la cola de espera.

# Función principal del controlador
def main():
  global estado
  print(f"Controlador esperando pedido")  # Mensaje inicial del controlador.
  mpdu = dg.receive_from(q_pedidos)       # Recibe un mensaje desde la cola de pedidos.
  while mpdu.hdr != "eof":                # Mientras no se reciba un mensaje de fin.
    print(f"Recibido {mpdu}")             # Imprime el mensaje recibido.
    match mpdu.hdr:                       # Evalúa el encabezado del mensaje.
      case "entra":                       # Caso para el comando "entra".
        entra_proc(mpdu.sdu)              # Llama a la función para manejar la entrada.
      case "sale":                        # Caso para el comando "sale".
        sale_proc(mpdu.sdu)               # Llama a la función para manejar la salida.
      case "stat":                        # Caso para el comando "stat".
        print(f"{grupo=} {estado=}")      # Imprime el estado actual.
      case "mult":                        # Caso para el comando "mult".
        estado[multiple] = True           # Activa el modo múltiple.
        print(f"Ahora la barrera es múltiple, {estado=}")  # Mensaje indicando el cambio.
      case "nomult":                      # Caso para el comando "nomult".
        estado[multiple] = False          # Desactiva el modo múltiple.
        print(f"Ahora la barrera no es múltiple  {estado=}")  # Mensaje indicando el cambio.
    if hay_lugar():                       # Verifica si hay lugar en la barrera.
      pasa_grupo()                        # Permite el paso de un grupo.
    print(f"Controlador esperando pedido")  # Mensaje indicando que el controlador sigue esperando.
    mpdu = dg.receive_from(q_pedidos)     # Recibe el siguiente mensaje.
  print("Controlador termina")            # Mensaje indicando que el controlador finaliza.

# Punto de entrada del programa
if __name__ == "__main__":
  main()  # Llama a la función principal.


