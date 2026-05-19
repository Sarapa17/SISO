from _redisconnect import redis_connect

r = redis_connect()
r.delete("contador_lectores")
r.delete("escritor_activo")
r.delete("escritor_espera")
r.delete("base_datos")
 
print("[Termina] Estado del sistema eliminado.")

# Claves utilizadas para la sincronización en Redis:
# 1. "contador_lectores": Lleva la cuenta de cuántos lectores están accediendo 
#                         al recurso. Se incrementa cuando un lector entra y se 
#                         decrementa cuando sale.
# 2. "escritor_activo": Indica si hay un escritor accediendo al recurso. Se crea 
#                       cuando un escritor entra y se elimina cuando sale.
# 3. "escritor_espera": Es una lista donde los escritores se agregan mientras 
#                       esperan su turno para escribir. Se usa para gestionar el 
#                       orden de espera de los escritores.
# DETALLES:
# 4. "base_datos": Es el recurso compartido que leen y escriben los procesos, 
#                  pero no es una clave de sincronización, sino de datos.