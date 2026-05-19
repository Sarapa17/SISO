import time

class Temporizador:
    def __enter__(self):
        self.inicio = time.time()
        print("⏱️ Iniciando temporizador...")
        return self  # opcional, pero útil si se quiere usar dentro del bloque

    def __exit__(self, tipo_excepcion, valor, traceback):
        self.fin = time.time()
        self.duracion = self.fin - self.inicio
        print(f"⏱️ Finalizado. Duración: {self.duracion:.4f} segundos")

if __name__ == "__main__":
    with Temporizador():
        for i in range(100000000):
            pass  # Simulamos una tarea que lleva tiempo
        # El temporizador se inicia al entrar en el bloque y se detiene al salir, 
        #     mostrando la duración total de la tarea.
        # El bloque `with` asegura que el temporizador se detenga incluso 
        #     si ocurre una excepción dentro del bloque.


