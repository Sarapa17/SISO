# 🚗 Ejercicio 04.04 – Carga de Vehículos (plataforma justa)

Este ejercicio simula un sistema de carga donde:

- Solo 2 vehículos pueden estar en la **plataforma**.
- Solo **uno** puede usar el **cargador** a la vez.
- Los vecinos no pueden cargar simultáneamente.
- Los vehículos cargan por **orden de llegada** (justo y rotativo).

---

## 📂 Archivos

- `vehiculo.py`: lógica completa de espera, orden y carga.
- `status.py`: muestra el estado general y de la plataforma.
- `termina.py`: limpia las claves Redis.
- `_redisconnect.py`: conexión común.

---

## ▶️ Cómo ejecutar

1. Iniciar Redis:
```
redis-server
```

2. Ejecutar:
```
python vehiculo.py 0
python vehiculo.py 1
...
python vehiculo.py 4
```

3. Consultar estado:
```
python status.py
```

4. Finalizar:
```
python termina.py
```

---

## ✅ Garantías

- Rotación justa por orden de llegada.
- Máximo 2 vehículos en plataforma.
- Exclusión de vecinos activos.
