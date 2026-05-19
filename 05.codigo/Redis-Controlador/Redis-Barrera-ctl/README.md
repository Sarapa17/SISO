# Barrera Distribuida con Redis y Datagramas

Este proyecto implementa una **barrera sincronizadora distribuida**, en la cual varios procesos deben coordinarse para ingresar juntos a una sección crítica (SC), utilizando **Redis** y **datagramas estructurados** como mecanismo de comunicación.

---

## 🗂 Estructura de archivos

| Archivo            | Descripción                                                                 |
|--------------------|------------------------------------------------------------------------------|
| `_setpath.py`      | Permite agregar dinámicamente el path donde se encuentra `datagram_modules.py`. |
| `control.py`       | Controlador central que gestiona la barrera: espera, entrada, salida, estado. |
| `proc.py`          | Representa un proceso que quiere ingresar a la sección crítica.              |
| `set_multiple.py`  | Habilita la barrera para permitir múltiples grupos simultáneamente.         |
| `status.py`        | Solicita al controlador que imprima el estado actual del sistema.           |
| `termina.py`       | Envía un mensaje de finalización al controlador.                            |

---

## ▶️ Instrucciones de ejecución

### 1. Ejecutar Redis

Asegurate de tener Redis corriendo localmente:
```bash
redis-server
```

---

### 2. Iniciar el controlador

En una terminal:
```bash
python control.py
```

---

### 3. Lanzar procesos

En otras terminales, lanzar procesos que desean entrar a la SC:
```bash
python proc.py
```

Ejecutá al menos 2 procesos para que se alcance el grupo mínimo.

---

### 4. Ver estado del sistema

En otra terminal:
```bash
python status.py
```

---

### 5. Activar modo múltiple (opcional)

Permite que entren múltiples grupos sin reiniciar el estado:
```bash
python set_multiple.py
```

---

### 6. Terminar la ejecución

Finaliza el controlador de forma ordenada:
```bash
python termina.py
```

---

## 🧠 ¿Qué se aprende con este proyecto?

- Cómo coordinar procesos distribuidos con Redis.
- Uso práctico de **barreras** para sincronizar grupos.
- Aplicación de datagramas como medio flexible y estructurado de comunicación.
- Separación entre lógica de sincronización (controlador) y lógica de procesos.

---

## 🔧 Notas técnicas

- Redis se usa como middleware distribuido mediante colas (`BarrQ_pedidos` y `BarrQ-espera`).
- Los mensajes son instancias de `MPDU` y se envían serializados como JSON.
- Los nombres de los procesos (`P12345`) se generan a partir de sus PID.
