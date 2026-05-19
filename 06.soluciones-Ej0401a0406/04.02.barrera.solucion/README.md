# 🧱 Ejercicio 04.02 – Barrera Distribuida

Este ejercicio implementa una **barrera de sincronización distribuida** utilizando Redis, donde un grupo de procesos deben esperar hasta que todos estén listos para continuar juntos.

---

## 📂 Archivos

- `controlador.py`: recibe los procesos y libera en grupos.
- `proc.py`: representa un proceso que espera en la barrera.
- `status.py`: muestra el estado actual de las colas.
- `termina.py`: elimina todas las colas de Redis.

---

## ▶️ Cómo usar

1. Iniciar Redis:
```
redis-server
```

2. En una terminal, ejecutar el controlador:
```
python controlador.py
```

3. En otras terminales, ejecutar procesos (mínimo 3):
```
python proc.py A
python proc.py B
python proc.py C
```

4. Ver estado:
```
python status.py
```

5. Finalizar el sistema:
```
python termina.py
```

---

## 🧠 Conceptos aplicados

- Coordinación de múltiples procesos distribuidos.
- Uso de Redis como mecanismo de sincronización.
- Implementación de una barrera lógica con colas.

---

## ✅ Requisitos

- Python 3.x
- Redis instalado y corriendo
- Paquete redis para Python:
```
pip install redis
```
