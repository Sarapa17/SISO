# 🍽️ Ejercicio 04.01 — Filósofos Comensales Distribuidos con Redis

Este ejercicio implementa el clásico problema de los filósofos comensales utilizando **Redis** como mecanismo de sincronización distribuida. Cada filósofo debe pensar, tomar sus dos tenedores (representados como claves en Redis), comer y luego liberarlos.

---

## 📂 Archivos incluidos

- `_redisconnect.py`: logica para la coneccion a redis.
- `filo.py`: lógica de ejecución de cada filósofo.
- `filo_modules.py`: funciones auxiliares para tomar, soltar tenedores y registrar acciones.
- `status.py`: muestra el estado de los tenedores.
- `inicializa.py`: inicia el sistema: la variable de control y los tenedores (listas).
- `termina.py`: limpia los recursos en Redis.

---

## ▶️ Ejecución del sistema

1. Iniciar Redis:

```
redis-server
```

2. Inicializar, iniciar el sistema :

    python3 inicializa.py

3. Ejecutar los filósofos (en terminales separadas):

```
python3 filo.py 0
python3 filo.py 1
...
python3 filo.py 4
```

4. Ver estado:

```
python3 status.py
```

5. Finalizar:

```
python3 termina.py
```

---

## ✅ Requisitos

- Redis
- Python 3.x
- Paquete redis:

```
pip install redis
```
