import filo_modules as fm  # Importa el módulo `filo_modules` y lo asigna al alias `fm`.

if __name__ == "__main__":         # Verifica si el archivo se está ejecutando directamente (no importado como módulo).
  import sys                       # Importa el módulo `sys` para manejar argumentos de línea de comandos.
  if len(sys.argv) != 2:           # Comprueba si se pasó exactamente un argumento (además del nombre del script).
    print("Uso: python filosofo.py <id_filosofo>")  # Muestra un mensaje de uso correcto si no hay argumentos válidos.
    sys.exit(1)                    # Termina la ejecución del programa con un código de error.

  id_filosofo = int(sys.argv[1])   # Convierte el argumento pasado (ID del filósofo) a un entero.
  filo = fm.Filosofo(id_filosofo)  # Crea una instancia de la clase `Filosofo` con el ID proporcionado.
  print(f"filo{id_filosofo}")      # Imprime un mensaje indicando el ID del filósofo.

  try:                             # Inicia un bloque `try` para manejar excepciones.
    while True:                    # Bucle infinito para simular el comportamiento del filósofo.
      print("Pensando")            # Imprime un mensaje indicando que el filósofo está pensando.
      filo.pensar()                # Llama al método `pensar` del objeto `filo`.
      input("Entre para comer (Ctl-D termina ...)")  # Espera a que el usuario presione Enter para continuar.
      filo.comer()                 # Llama al método `comer` del objeto `filo`.
  except EOFError:                 # Captura la excepción `EOFError` (cuando el usuario presiona Ctrl+D).
    print(f"filo{id_filosofo} termina.")  # Imprime un mensaje indicando que el filósofo ha terminado.

