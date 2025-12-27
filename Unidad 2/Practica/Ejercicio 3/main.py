from manejadorDep import manejador
from claseAccidente import accidente

def menu():
    print("1) Mostrar nombre y cantidad de accidentes de un departamento\n 2) Mayor cantidad de accidentes\n 3) Accidentes totales año pasado\n 4) Mostrar datos\n 5) Salir\n")


if __name__=='__main__':
    m=manejador()
    m.cargar()
    menu()
    i=int(input("Elija una opcion:\n"))
    c=accidente()
    c.registrar()
    while i!=5:
        if i==1:
            c.mostrar(m)
        elif i==2:
            c.maximo(m)
        elif i==3:
            p=m.buscarPos()
            c.buscarNom(p)
        menu()
        i=int(input("Elija una opcion:\n"))
        

        