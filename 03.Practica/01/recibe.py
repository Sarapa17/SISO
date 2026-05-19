import redis 
r = redis.Redis(host='localhost', port=6379, decode_responses=True) 
mensaje=r.brpop("micola")      # bloqueante 
print (f"Recibido {mensaje}") 
r.close()
