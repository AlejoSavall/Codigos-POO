from gestorBiblioteca import gestorBiblioteca

def menu(g):
    print("1) Mostrar lista de libros\n2) Agregar Libro\n3) Eliminar libro\n4) Buscar libro\n")
    i=int(input("Seleccione una opcion\n"))
    while i!=5:
        if i==1:
            g.mostrar()
        elif i==2:
            g.agregarLibro1()
        elif i==3:
            g.eliminar()
        elif i==4:
            g.buscarLibro()
        print("1) Mostrar lista de libros\n2) Agregar Libro\n3) Eliminar libro\n4) Buscar libro\n")
        i=int(input("Seleccione una opcion\n"))

if __name__== "__main__":
    g=gestorBiblioteca()
    g.cargar()
    menu(g)