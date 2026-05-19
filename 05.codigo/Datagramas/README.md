# 📦 Módulo: datagram_modules.py

Este módulo define las clases base para implementar **comunicación distribuida estructurada** utilizando **Redis** y **Python**. Es la pieza central que usan todos los ejercicios de esta materia (filósofos, barrera, mutex) para intercambiar mensajes en forma de datagramas y coordinar procesos distribuidos.

---

## 📚 Contenido del módulo

### 1. `class MPDU`
Unidad estructurada de mensaje.

> **MPDU** significa *Message Protocol Data Unit* y representa el mensaje que viaja entre procesos.

#### Atributos:
- `hdr` (str): Cabecera del mensaje. Describe el tipo, origen u otra metadata para el sistema.
- `sdu` (str): Datos útiles de aplicación (contenido del mensaje).

#### Métodos:
- `to_json()`: Serializa el MPDU a una cadena JSON.
- `from_json(str)`: Deserializa un JSON y lo transforma en MPDU.
- `__str__()`: Representación legible del datagrama.

---

### 2. `class Datagrama`
Clase auxiliar que encapsula las operaciones de envío y recepción de MPDU sobre Redis.

#### Funciones clave:
- `send_to(clave, mpdu)`: Encola un datagrama serializado en Redis.
- `receive_from(clave)`: Espera y recupera un datagrama desde una lista específica.
- `receive_from_multiple(claves)`: Escucha varias colas y devuelve la primera que tenga mensajes.
- `cant_cola(cola)`: Devuelve la cantidad de mensajes en la cola indicada.

---

### 3. `class Mutex`
Implementación de **exclusión mutua distribuida** usando Redis.

#### Funcionamiento:
- Usa una lista como cola de tokens (`Mutex_Q_id`) para permitir que **solo un proceso a la vez entre a una sección crítica**.
- Funciona como un **candado distribuido** entre procesos remotos.

#### Métodos:
- `__enter__` / `__exit__`: Se usa con `with` para adquirir/liberar el mutex automáticamente.
- `remove()`: Elimina completamente el mutex de Redis.

---

## 🔧 Configuración por defecto

- Host Redis: `localhost`
- Puerto: `6379`
- Respuestas decodificadas como string (`decode_responses=True`)

---

## 🧠 ¿Por qué es útil en este contexto?

- Estandariza los mensajes entre procesos distribuidos.
- Permite construir **protocolos distribuidos** sobre Redis.
- Facilita la coordinación de problemas clásicos (filósofos, lectores-escritores, barrera).
- Separa **control (hdr)** de **contenido (sdu)**.

---

## 📁 Dependencias

- `redis` – Cliente Redis para Python  
  Instalación: `pip install redis`
- `json`, `typing`, `contextlib` – módulos estándar

---

## 🧪 Ejemplo práctico mínimo

```python
from datagram_modules import Datagrama, MPDU

dgram = Datagrama()
msg = MPDU(hdr="permiso", sdu="procA")
dgram.send_to("cola1", msg)
recibido = dgram.receive_from("cola1")
print(recibido)
```
