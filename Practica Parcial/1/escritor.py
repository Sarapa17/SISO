import redis

r = redis.Redis(host='localhost', port=6379, decode_responses=True)

r.set("recurso","datoImportante")
print("Dato guardado en 'recurso'")
r.close()
