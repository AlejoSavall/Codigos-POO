from gestorCabañas import gestorCabaña
from gestorReservas import gestorReserva

def menu():
    print("1) Mostrar capacidad de una cabaña\n2)")

if __name__=='__main__':
    c=gestorCabaña()
    r=gestorReserva()
    c.cargar()
    r.cargar()
    menu()
    i=int(input("Elija una opcion:"))
    while i!=3:
        if i==1:
           c.buscar(r) 
        menu()
        i=int(input("Elija una opcion:"))