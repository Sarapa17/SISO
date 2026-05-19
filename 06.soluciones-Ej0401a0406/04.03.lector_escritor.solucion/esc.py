from lye_modules import Escritor  # Importa la clase Escritor desde el módulo lye_modules
import sys                    # Importa el módulo sys para acceder a los argumentos de la línea de comandos

if len(sys.argv) > 1:         # Si se pasó al menos un argumento por línea de comandos
    nombre = sys.argv[1]      # Usa el primer argumento como nombre
else:   
    nombre = "Escritor"       # Si no, usa "Escritor" como nombre por defecto
    
escritor = Escritor(nombre=nombre)  # Crea una instancia de Escritor con el nombre dado
escritor.entrar()             # Llama al método entrar() del escritor
input("Presione Enter para que escriba...")  # Espera a que el usuario presione Enter
escritor.escribir()           # Llama al método escribir() del escritor
input("Presione Enter para continuar...")  # Espera a que el usuario presione Enter nuevamente
escritor.salir()              # Llama al método salir() del escritor
