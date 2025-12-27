from gestorAlquiler import gestorAlquiler
from gestorCancha import gestorCancha

def menu():
    print("1) Listado ordenado por hora y minuto los alquieres\n2) Mostrar la cantidad total de minutos que estuvo alquilada una cancha\n3) Salir")

if __name__=="__main__":
    a=gestorAlquiler()
    c=gestorCancha()
    a.cargar()
    c.cargar()
    menu()
    i=int(input("Elija una opcion\n"))
    while i!=3:
        if i==1:
            a.formato(c)
        elif i==2:
            a.mostrarTotal()
        menu()
        i=int(input("Elija una opcion\n"))