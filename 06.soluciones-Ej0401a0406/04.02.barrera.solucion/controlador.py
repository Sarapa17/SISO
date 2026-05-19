from _redisconnect import redisconnect  # Importa la función de conexión personalizada a Redis
r = redisconnect()                      # Establece la conexión con el servidor Redis

# Controlador de la barrera
cola_pedidos = "BarrQ_pedidos"          # Nombre de la cola donde llegan los pedidos
cola_espera = "BarrQ_espera"            # Nombre de la cola donde se ponen los procesos en espera
N = 3                                   # tamaño del grupo mínimo

print("[Controlador] Esperando procesos...")  # Mensaje informativo

grupo = []                              # Lista para almacenar los procesos que llegan

while True:                             # Bucle principal
    proc = r.blpop(cola_pedidos)[1]     # Espera y obtiene un proceso de la cola (sin decodificar)
    grupo.append(proc)                  # Añade el proceso recibido al grupo actual
    print(f"[Controlador] Recibido: {proc} ({len(grupo)}/{N})")  # Muestra el proceso recibido y el tamaño del grupo

    if len(grupo) == N:                                 # Si el grupo alcanza el tamaño mínimo
        print(f"[Controlador] Liberando grupo de {N}")  # Mensaje informativo
        for nombre in grupo:                            # Para cada proceso en el grupo
            r.rpush(cola_espera, nombre)                # Lo añade a la cola de espera
        grupo = []                                      # Vacía el grupo para el siguiente ciclo

        # ¿Es modo múltiple?
        multip = r.get("barrera_multip")                # Obtiene el modo de la barrera (sin decodificar)
        if not multip or multip != "1":                 # Si no está en modo múltiple
            print("[Controlador] Finalizando tras liberar un grupo (modo único)")  # Mensaje informativo
            break                                       # Sale del bucle y termina el programa

