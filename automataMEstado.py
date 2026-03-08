# Simulación de un horno de microondas usando máquina de estados

class Microondas:

    def __init__(self):
        self.estado = "APAGADO"
        self.tiempo = 0

    def mostrar_estado(self):
        print(f"\nEstado actual: {self.estado}")

    def abrir_puerta(self):
        if self.estado == "APAGADO":
            self.estado = "PUERTA_ABIERTA"
        else:
            print("No se puede abrir la puerta en este estado.")

    def cerrar_puerta(self):
        if self.estado == "PUERTA_ABIERTA":
            self.estado = "LISTO"
        else:
            print("La puerta ya está cerrada.")

    def ingresar_tiempo(self, segundos):
        if self.estado == "LISTO":
            self.tiempo = segundos
            print(f"Tiempo configurado: {self.tiempo} segundos")
        else:
            print("Primero debes cerrar la puerta.")

    def iniciar(self):
        if self.estado == "LISTO" and self.tiempo > 0:
            self.estado = "COCINANDO"
            print("Microondas en funcionamiento...")
            for i in range(self.tiempo, 0, -1):
                print(f"Tiempo restante: {i} segundos")
            self.estado = "FINALIZADO"
            print("La comida está lista.")
        else:
            print("Configura el tiempo antes de iniciar.")

    def detener(self):
        if self.estado == "COCINANDO":
            self.estado = "DETENIDO"
            print("Microondas detenido.")
        else:
            print("No hay cocción en proceso.")


# Programa principal
micro = Microondas()

while True:
    micro.mostrar_estado()

    print("\nOpciones:")
    print("1. Abrir puerta")
    print("2. Cerrar puerta")
    print("3. Ingresar tiempo")
    print("4. Iniciar microondas")
    print("5. Detener")
    print("6. Salir")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        micro.abrir_puerta()

    elif opcion == "2":
        micro.cerrar_puerta()

    elif opcion == "3":
        segundos = int(input("Ingrese el tiempo en segundos: "))
        micro.ingresar_tiempo(segundos)

    elif opcion == "4":
        micro.iniciar()

    elif opcion == "5":
        micro.detener()

    elif opcion == "6":
        print("Programa terminado.")
        break

    else:
        print("Opción inválida.")