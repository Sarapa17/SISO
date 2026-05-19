from _redisconnect import redisconnect
r = redisconnect()
r.set("filosofos_activo", 1)          # Inicializa la variable de control
for i in range(5):
    r.rpush(f"tenedor_{i}", "libre")  # Inicializa los tenedores