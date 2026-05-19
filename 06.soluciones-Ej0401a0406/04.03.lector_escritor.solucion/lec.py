from lye_modules import Lector  # Importa la clase Lector desde el módulo lye_modules
import sys                 # Importa el módulo sys para acceder a los argumentos de la línea de comandos

if len(sys.argv) > 1:      # Si se pasó al menos un argumento adicional por línea de comandos
    nombre = sys.argv[1]   # Asigna el primer argumento a la variable nombre
else:   
    nombre = "Lector"      # Si no se pasó argumento, asigna "Lector" como nombre por defecto

lector = Lector(nombre=nombre)  # Crea una instancia de Lector con el nombre especificado
lector.entrar()            # Llama al método entrar() del objeto lector

input("Presione Enter para que lea...")  # Espera a que el usuario presione Enter antes de continuar
lector.leer()              # Llama al método leer() del objeto lector

input("Presione Enter para continuar...")  # Espera a que el usuario presione Enter antes de continuar
lector.salir()             # Llama al método salir() del objeto lector
