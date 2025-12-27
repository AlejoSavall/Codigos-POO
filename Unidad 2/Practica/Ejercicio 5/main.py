import csv
from manejadorBecas import manejadorBecas
from ManejadorBeneficiarios import manejadorBene

def menu():
    print("1) Informar los beneficiados e importe\n2)Informar si el beneficiario tiene más de una beca\n3)Mostrar los beneficiarios ordenados de mayor a menor por Facultad\n4)Mostrar beneficiarios con promedio mayor a 8 sin beca de ayuda económica\n")

if __name__== '__main__':
    b=manejadorBene()
    m=manejadorBecas()
    b.cargar()
    m.cargar()
    
    menu() 
    i=int(input("Seleccione una opcion:\n"))
    while i!=5:
        if i==1:
            m.mostrar(b)
        elif i==2:
            b.contarBecas()
        elif i==3:
            print("Lista sin ordenar\n")
            b.mostrarLista()
            print("Lista ordenada\n")
            b.ordenar()
            b.mostrarLista()
        elif i==4:
            b.listar()
        menu()
        i=int(input("Seleccione una opcion:\n"))
        
            

        