# 🛗 Ejercicio 04.05 – Ascensor por Grupos (versión corregida)

Simula un ascensor que:
- Parte solo con al menos 2 personas.
- Sube máximo 2 por vez.
- Deja el grupo limpio para el próximo viaje.

---

## Archivos

- `persona.py`: representa a una persona que espera y sube.
- `status.py`: muestra quién está en el ascensor o esperando.
- `termina.py`: reinicia el sistema.
- `_redisconnect.py`: conexión Redis.

---

## Cómo ejecutar

1. Iniciar Redis:
```
redis-server
```

2. Ejecutar personas:
```
python persona.py A
python persona.py B
python persona.py C
```

3. Ver estado:
```
python status.py
```

4. Finalizar:
```
python termina.py
```

---

## Garantías

✅ Espera mínimo 2 personas.  
✅ No permite más de 2 por viaje.  
✅ Limpieza controlada del grupo.  
✅ Comportamiento tipo "barrera por tandas".
