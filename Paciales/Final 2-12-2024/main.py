from gestorMedios import gestorMedio

def menu(g):
    print("1) Mostrar lista\n2) Agregar medio\n3) Buscar\n4) Mostrar indice\n5) Salir\n")
    i=int(input("Seleccione una opcion: "))
    while i!=5:
        if i==1:
            g.mostrar()
        elif i==2:
            try:
                g.agregarMedio()
            except IOError:
                 print("Frecuencia ya existente\n")
        elif i==3:
                try:
                    g.buscar()
                except Exception:
                     print("Nombre no encontrado\n")
        elif i==4:
             g.mostrarM()
        print("1) Mostrar lista\n2) Agregar medio\n3) Buscar\n4) Mostrar indice\n5) Salir\n")
        i=int(input("Seleccione una opcion:"))

if __name__=='__main__':
    g=gestorMedio()
    g.cargarMedios()
    g.cargarProgramas()
    menu(g)