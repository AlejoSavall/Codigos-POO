from gestorColectivos import manejadorColectivo
from gestorTramos import manejadorTramos

def menu(gc,gt):
    print("1) Buscar chofer\n2) Mostrar tramos\n3) Mostrar colectivos\n4) Mostrar kilometros\n")
    i=int(input("Seleccione una opcion\n"))
    while i!=6:
        if i==1:
            gc.buscarChofer(gt)
        elif i==2:
            gt.mostrarTra()
        elif i==3:
            gc.mostrarCol()
        elif i==4:
            gc.kilometros(gt)
        print("1) Buscar chofer\n2) Mostrar tramos\n3) Mostrar colectivos\n4) Mostrar kilometros\n")
        i=int(input("Seleccione una opcion\n"))

if __name__=='__main__':
    gc=manejadorColectivo()
    gt=manejadorTramos()
    gc.cargar()
    gt.cargar()
    menu(gc,gt)