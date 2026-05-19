# 📚 Ejercicio 04.06 – Sala de Lectura con Proyector

Este ejercicio simula una sala donde:

- Lectores pueden entrar y leer libremente si el proyector está apagado.
- Un proyectorista puede encender el proyector solo cuando no hay lectores.
- Mientras el proyector está activo, nadie puede ingresar.

---

## 📂 Archivos

- `lector.py`: simula un lector que entra y sale.
- `proyectorista.py`: simula quien enciende y usa el proyector.
- `status.py`: muestra quiénes están en la sala o usando el proyector.
- `termina.py`: limpia el estado del sistema.
- `_redisconnect.py`: conexión a Redis.

---

## ▶️ Cómo ejecutar

1. Iniciar Redis:
```
redis-server
```

2. Ejecutar lectores:
```
python lector.py Ana
python lector.py Juan
```

3. Ejecutar proyectorista:
```
python proyectorista.py Pablo
```

4. Consultar estado:
```
python status.py
```

5. Finalizar estado:
```
python termina.py
```

---

## ✅ Garantías

- Exclusión mutua entre lectores y el proyector.
- Lectores pueden entrar concurrentemente si el proyector está apagado.
- Proyectorista espera a que no haya lectores.
