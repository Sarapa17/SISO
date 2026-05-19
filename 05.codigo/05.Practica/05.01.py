'''
Ejercicio 05.01 - "Notificación distribuida de alertas ambientales"
Se desea simular un sistema distribuido de monitoreo de sensores ambientales (ej. temperatura o gases) donde varios nodos sensores funcionan
como productores de alertas, y un centro de control actúa como receptor de las mismas. Cada sensor envía una alerta cuando detecta un valor fuera de rango. El centro de control registra los eventos y puede imprimirlos en pantalla.
Objetivo:
• Implementar un sistema con Redis y el módulo Datagrama, donde los procesos sensor envían alertas con datagramas a una cola, y un proceso controlador
escucha esa cola y procesa los mensajes.

Requisitos
1. Cada mensaje debe tener una estructura con:
    hdr:
    - "tipo": "alerta"
    - "sensor": id_ del_sensor
    sdu:
    - "valor": valor_medido
    - "umbral": valor_umbral
    - "unidad": unidad
2. El controlador debe imprimir los mensajes recibidos con formato legible.
3. Deben poder ejecutarse múltiples sensores a la vez.
4. Se sugiere desarrollar además un programa para termine la ejecución del controlador.
'''

def main():
    print()

main()