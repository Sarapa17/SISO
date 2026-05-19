
#  envia un mensaje usando servicio con conexión 
import redis
r = redis.Redis(host='localhost', port=6379, decode_responses=True) 
mensaje= "Mensaje 2" 
r.lpush("micola",mensaje) 
print (f"Enviado {mensaje}") 
r.close() 
