from _redisconnect import redis_connect             # Importa la función para conectar con Redis

r = redis_connect()                                 # Establece la conexión con la base de datos Redis

print("🚦 Estado general:")                         # Imprime el título del estado general
print("Vehículos en plataforma:", r.get("vehiculos_en_plataforma") or "0")  # Muestra la cantidad de vehículos en la plataforma, o 0 si no hay datos
print("Cargador ocupado por:", r.get("cargador_ocupado") or "libre")        # Indica qué vehículo está usando el cargador, o "libre" si ninguno

print("\n📋 Plataforma (orden de llegada):")       # Imprime el título de la lista de la plataforma
plataforma = r.lrange("plataforma_queue", 0, -1)    # Obtiene la lista de vehículos en la plataforma en orden de llegada
for i, nombre in enumerate(plataforma):             # Recorre cada vehículo en la plataforma
    estado = "Cargando" if nombre == r.get("cargador_ocupado") else "En espera"  # Determina si el vehículo está cargando o esperando
    print(f"{i+1}. {nombre} - [{estado}]")          # Imprime el número, nombre y estado del vehículo

print("\n📋 Estado por vehículo:")                 # Imprime el título del estado por vehículo
for i in range(5):                                  # Recorre los vehículos del 0 al 4
    nombre = f"vehiculo_{i}"                        # Genera el nombre del vehículo
    if nombre == r.get("cargador_ocupado"):         # Si el vehículo está usando el cargador
        print(f"{nombre}: 🔌 Cargando")             # Imprime que está cargando
    elif r.exists(f"cargando_{i}"):                 # Si el vehículo está en la plataforma esperando
        print(f"{nombre}: 🕓 En espera en plataforma")  # Imprime que está en espera
    else:                                           # Si el vehículo no está en la plataforma
        print(f"{nombre}: 💤 Fuera de plataforma")  # Imprime que está fuera de la plataforma
