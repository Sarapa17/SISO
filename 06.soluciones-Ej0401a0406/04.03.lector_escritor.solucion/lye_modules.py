from _redisconnect import redis_connect  # Importa la función para conectar con Redis
import time                          # Importa el módulo time para pausas
import random                        # Importa el módulo random para generar valores aleatorios

r = redis_connect()                  # Establece la conexión con Redis

RECURSO = "base_datos"               # Define el nombre del recurso compartido

class Lector:                        # Define la clase Lector
    def __init__(self, nombre):      # Constructor de la clase
        self.nombre = nombre         # Guarda el nombre del lector

    def entrar(self):                # Método para entrar a leer
        while r.exists("escritor_activo"):  # Espera si hay un escritor activo
            time.sleep(0.5)          # Pausa medio segundo
        r.incr("contador_lectores")  # Incrementa el contador de lectores
        print(f"[{self.nombre}] Entró a leer.")  # Mensaje de entrada

    def leer(self):                  # Método para leer el recurso
        valor = r.get(RECURSO)       # Obtiene el valor del recurso
        if valor is None:            # Si no hay valor
            valor = "No hay datos disponibles"  # Mensaje por defecto
        print(f"[{self.nombre}] Leyendo: {valor}")  # Muestra lo leído
        time.sleep(1)                # Pausa un segundo

    def salir(self):                 # Método para salir de leer
        r.decr("contador_lectores")  # Decrementa el contador de lectores
        print(f"[{self.nombre}] Salió de leer.")  # Mensaje de salida

class Escritor:                      # Define la clase Escritor
    def __init__(self, nombre):      # Constructor de la clase
        self.nombre = nombre         # Guarda el nombre del escritor

    def entrar(self):                # Método para entrar a escribir
        r.rpush("escritor_espera", self.nombre)  # Se agrega a la lista de espera de escritores
        while int(r.get("contador_lectores") or 0) > 0 or r.exists("escritor_activo"):  # Espera si hay lectores o escritor activo
            time.sleep(0.5)           # Pausa medio segundo
        r.set("escritor_activo", self.nombre)  # Marca que hay un escritor activo
        r.lrem("escritor_espera", 0, self.nombre)  # Se elimina de la lista de espera
        print(f"[{self.nombre}] Entró a escribir.")  # Mensaje de entrada

    def escribir(self):               # Método para escribir en el recurso
        nuevo_valor = f"Dato-{random.randint(100,999)}"  # Genera un nuevo valor aleatorio
        r.set(RECURSO, nuevo_valor)   # Escribe el nuevo valor en el recurso
        print(f"[{self.nombre}] Escribió: {nuevo_valor}")  # Mensaje de escritura
        time.sleep(1)                 # Pausa un segundo

    def salir(self):                  # Método para salir de escribir
        r.delete("escritor_activo")   # Elimina la marca de escritor activo
        print(f"[{self.nombre}] Salió de escribir.")  # Mensaje de salida


