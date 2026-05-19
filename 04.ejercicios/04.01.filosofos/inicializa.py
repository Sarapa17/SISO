from _redisconnect import redisconnect
r = redisconnect()
r.set("filosofos_activo", 1)         
for i in range(5):
    r.rpush(f"tenedor_{i}", "libre")  