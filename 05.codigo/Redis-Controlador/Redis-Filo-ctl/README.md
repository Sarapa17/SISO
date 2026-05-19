# Filósofos Comensales Distribuidos con Redis y Datagramas

Este proyecto implementa el problema clásico de los filósofos comensales de forma **distribuida**, utilizando **Redis** como middleware de comunicación y **datagramas estructurados** para el intercambio de mensajes.

Cada filósofo es un proceso independiente que se comunica con un proceso central (el controlador), quien administra el uso de los tenedores.

---

## 🗂 Estructura de archivos

| Archivo                | Rol                                                                 |
|------------------------|----------------------------------------------------------------------|
| `_setpath.py`          | Agrega el path del módulo de datagramas para permitir importaciones.|
| `controlador.py`       | Proceso central que gestiona los tenedores y otorga permisos.       |
| `controlador_modules.py` | Lógica del controlador (asignación y liberación de recursos).    |
| `filo.py`              | Proceso que representa a un filósofo individual.                    |
| `filo_modules.py`      | Lógica del filósofo: pensar, pedir permiso, comer y liberar.        |
| `status.py`            | Envía al controlador una solicitud para imprimir el estado actual. |
| `termina.py`           | Envía al controlador un mensaje para finalizar la ejecución.        |

---

## 🛠 Requisitos

- Tener **Redis** instalado y corriendo localmente:
  ```bash
  redis-server
  ```

- Tener instalado el paquete de cliente Redis para Python:
  ```bash
  pip install redis
  ```

---

## ▶️ Instrucciones de uso

### 1. Ejecutar el controlador
En una terminal:
```bash
python controlador.py
```

### 2. Ejecutar los filósofos
En otras 5 terminales (una por filósofo):
```bash
python filo.py 0
python filo.py 1
python filo.py 2
python filo.py 3
python filo.py 4
```

Cada filósofo pensará, y luego de presionar `<Enter>`, intentará comer. Si no puede, esperará permiso.

### 3. Consultar el estado general
En otra terminal:
```bash
python status.py
```

### 4. Finalizar la ejecución
Para cerrar el controlador de forma ordenada:
```bash
python termina.py
```

---

## 🧠 ¿Qué se aprende con este proyecto?

- Coordinación distribuida con Redis.
- Aplicación de exclusión mutua entre procesos independientes.
- Comunicación estructurada usando datagramas (separando control y datos).
- Simulación realista de un sistema colaborativo.

---

## 🔧 Notas

- Si usás este código dentro de una carpeta diferente, asegurate de ajustar los `addPath(...)` en cada archivo para que apunten correctamente al módulo `datagram_modules.py`.
- Se recomienda usar `Ctrl+D` para salir de los filósofos (o `Ctrl+Z` + `Enter` en Windows).
