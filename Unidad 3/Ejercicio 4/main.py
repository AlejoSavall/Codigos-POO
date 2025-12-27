from gestroPlan import gestorPlan

def menu(g):
    print("1) Buscar por indice\n2) Contar cobertura\n3) Mostrar compañias con canales internacionales\n4) Mostrar planes\n5) Salir\n")
    i=int(input("Seleccione una opcion\n"))
    while i!=5:
        if i==1:
            g.buscarPorIndice()
        elif i==2:
            g.contar()
        elif i==3:
            g.canalesInter()
        elif i==4:
            g.mostrar()
        print("1) Buscar por indice\n2) Contar cobertura\n3) Mostrar compañias con canales internacionales\n4) Mostrar planes\n5) Salir\n")
        i=int(input("Seleccione una opcion\n")) 
            
if __name__=='__main__':
    gP=gestorPlan()
    gP.cargar()
    menu(gP)