# 📖 Ejercicio 04.03 — Lectores y Escritores Distribuidos (Versión con Recurso Compartido)

Esta versión implementa el problema clásico de lectores y escritores usando Redis,
asegurando que:

- Varios lectores puedan leer simultáneamente.
- Un único escritor tenga acceso exclusivo.
- El acceso se realice sobre un recurso real llamado `"base_datos"`.

---

## 📂 Archivos

- `lec.py`: ejecuta un lector.
- `esc.py`: ejecuta un escritor.
- `lye_modules.py`: lógica de sincronización y acceso al recurso.
- `_redisconnect.py`: conexión a Redis.
- `status.py`: consulta el estado del sistema.
- `termina.py`: limpia el estado de Redis.

---

## ▶️ Cómo ejecutar

1. Iniciar Redis:

```
redis-server
```

2. Ejecutar uno o más lectores:

```
python lec.py
```

3. Ejecutar uno o más escritores:

```
python esc.py
```

4. Ver el estado:

```
python status.py
```

5. Finalizar:

```
python termina.py
```

---

## ✅ Características

- Sincronización segura entre lectores y escritores.
- Uso de recurso compartido visible por consola.
- Garantías de exclusión mutua para escritura.
