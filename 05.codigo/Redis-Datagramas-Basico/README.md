# Comunicación distribuida con Redis y Python usando datagramas

Este proyecto demuestra cómo utilizar Redis como middleware para coordinar procesos distribuidos que se comunican mediante **datagramas estructurados (MPDU)**, e implementa un **mutex distribuido** para exclusión mutua.

---

## 🧩 ¿Qué es un datagrama?

Un datagrama en este contexto es un mensaje estructurado que encapsula dos partes:

- `hdr`: cabecera del mensaje (para el sistema)
- `sdu`: datos de servicio (contenido útil del mensaje)

Los mensajes se serializan como JSON para enviarse por listas de Redis.

---

## 📁 Archivos incluidos

| Archivo                 | Rol                                                                       |
| ----------------------- | ------------------------------------------------------------------------- |
| `datagram_modules.py` | Define las clases `MPDU`, `Datagrama` y `Mutex` para comunicación. |
| `envia.py`            | Envía mensajes a una cola Redis usando datagramas.                       |
| `recibe.py`           | Recibe mensajes desde una cola Redis y los interpreta.                    |
| `recibe_multiples.py` | Escucha múltiples colas y responde al primer mensaje disponible.         |
| `prueba_mutex.py`     | Demuestra el uso de exclusión mutua con un `Mutex` distribuido.        |

---

## ▶️ Ejecución y pruebas

### Requisitos

- Redis corriendo localmente:

  ```bash
  redis-server
  ```
- Python con `redis-py` instalado:

  ```bash
  pip install redis
  ```

---

### 1. Prueba de envío y recepción con datagramas

**Terminal A:**

```bash
python recibe.py
```

**Terminal B:**

```bash
python envia.py
```

- Escribí mensajes en la Terminal B.
- Observá cómo se reciben en la Terminal A como objetos MPDU.
- Para terminar 'envia', entrar `Ctrl+z` o escribí `EOF` para finalizar 'recibe'.

---

### 2. Prueba con múltiples colas

**Terminal A:**

```bash
python recibe_multiples.py
```

**Terminal B:**

```bash
python envia.py q_dos
```

- El receptor esperará mensajes en `q_uno`, `q_dos`, o `q_tres`.
- El mensaje enviado será procesado desde la primera cola que lo reciba.

---

### 3. Prueba de sección crítica (mutex)

**Terminal A:**

```bash
python prueba_mutex.py
```

**Terminal B (inmediatamente después):**

```bash
python prueba_mutex.py
```

- Solo uno podrá entrar a la sección crítica.
- El otro deberá esperar hasta que se libere el `mutex`.

---

## 🧠 Qué se demuestra

- Comunicación estructurada distribuida.
- Desacoplamiento entre emisores y receptores mediante Redis.
- Exclusión mutua en sistemas distribuidos.
- Uso práctico de datagramas como formato extensible.

---

## 🧹 Limpieza opcional

Para borrar el mutex:

```bash
python prueba_mutex.py
# Al salir, escribir 'd' para eliminarlo
```
