import redis

_redis_connect = {
    "host" : "localhost",
    "port" : 6379,
    "decode_responses" : True,
    "password" : ""
}

def redisconnect(decode_value=True):
    r = redis.Redis(
        host=_redis_connect["host"],
        port=_redis_connect["port"],
        decode_responses=_redis_connect["decode_responses"],
        password=_redis_connect["password"]
    )
    return r

def check_redis():
    try:
        r = redisconnect()
        r.ping()
        print("Conexion a Redis exitosa")
    except redis.ConnectionError:
        print("Error de conexion a Redis")
    except Exception as e:
        print(f"Error inesperado: {e}")
    finally:
        try:
            r.close()
            print("Conexion a Redis cerrada")
        except:
            pass

if __name__ == "__main__":
    check_redis()