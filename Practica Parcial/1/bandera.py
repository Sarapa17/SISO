import redis

r = redis.Redis(host="localhost", port=6379, decode_responses=True)

r.set("sistema_activo", "1")
print(f"Existe sistema_activo? {r.exists('sistema_activo')}")

if r.exists("sistema_activo"):
    print("El sistema está activo.")
    
r.delete("sistema_activo")
print(f"Existe sistema_activo? {r.exists('sistema_activo')}")

r.close()   