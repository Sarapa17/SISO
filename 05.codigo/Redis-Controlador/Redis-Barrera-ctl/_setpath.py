import os
import sys

def addPath(mi_path=""):
    '''Agregar el directorio de la biblioteca al path'''
    dir_actual = os.path.dirname(os.path.abspath(__file__))          # Obtener el directorio actual del script que está corriendo
    dir_biblio = os.path.abspath(os.path.join(dir_actual, mi_path))  # Obtener el directorio donde se encuentra la biblioteca
    sys.path.append(dir_biblio)                                      # Agregar el directorio dir_biblio al path
    

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 
# Colocar el siguiente código en su script para agregar el directorio de la biblioteca al path
'''
from _setpath import addPath 
addPath("../Datagramas")      # Llama a la función para agregar el directorio de interes al path
'''
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 


# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 
    ## EJEMPLOS DE USO:
    #dir_padre = os.path.abspath(os.path.join(dir_actual, '..'))                # Obtener el directorio anterior "el padre del actual del script"
    #dir_biblio = os.path.abspath(os.path.join(dir_actual, '../Datagramas'))    # Obtener un subdirectorio dentro del padre delscript actual
    #sys.path.append(dir_biblio)                                                # Agregar el directorio dir_biblio al path
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - 
