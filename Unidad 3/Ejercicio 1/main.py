from gestorHotel import gestorHotel

def menu(m):
    print("1) Agregar Habitacion\n2) Reservar habitacion\n3) Mostrar lista de habitaciones\n4) Liberar una habitacion\n9) Salir\n")
    i=int(input("Seleccione una opcion\n"))
    while i!=9:
        if i==1:
            m.agregar()
        elif i==2:
            m.reserva()
        elif i==3:
            m.mostrar()
        elif i==4:
            m.liberar()
        print("1) Agregar Habitacion\n2) Reservar habitacion\n3) Mostrar lista de habitaciones\n4) Liberar una habitacion\n9) Salir\n")
        i=int(input("Seleccione una opcion\n"))


if __name__ == "__main__":
    m=gestorHotel()
    m.cargar()
    menu(m)