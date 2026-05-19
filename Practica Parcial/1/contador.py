import redis

r = redis.Redis(host="localhost", port=6379, decode_responses=True)

r.incr("Contador")
r.incr("Contador")
r.incr("Contador")
print(r.get("Contador"))

r.decr("Contador")
print(r.get("Contador"))