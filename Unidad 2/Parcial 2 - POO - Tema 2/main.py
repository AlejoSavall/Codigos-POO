#Alejo Savall - 46543870 - E010-251

from gestorMovilidad import controladorMovilidad
from gestorGastos import controladorGastos


def menu():
    print("1) Mostrar los gastos que ha tenido una patente y el total en el mes de abril\n2) Mostrar los gastos que se produjeron en una fecha\n3) Mostrar sin ordenar\n4) Ordenar por fecha\n5) Mostrar los datos ordenados\n6) salir\n")


if __name__=='__main__':
    m=controladorMovilidad()
    g=controladorGastos()
    m.cargar()
    g.cargar()
    menu()
    i=int(input("Elija una opcion:"))
    while i!=5:
        if i==1:
            m.buscar(g)
        if i==2:
            g.buscarFecha()
        if i==3:
            g.mostrar()
        if i==4:
            g.ordenar()
            g.mostrar()
        if i==5:
            g.buscarMov(g)
        menu()
        i=int(input("Elija una opcion:"))