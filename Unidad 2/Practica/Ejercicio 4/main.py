from manejadorCarrera import manejadorCarre
from manejadorFacultad import manejadorFacu

def menu():
    print("1) Cargar datos de las carreras\n 2) Cargar datos de las facultades\n")

if __name__=='__main__':
    f=manejadorFacu()
    c=manejadorCarre()
    f.cargar()
    c.cargar()
    menu()
    i=int(input("Elija una opcion:\n"))
    while i!=5:
        if i==1:
            c.buscarNom(f)