from gestorMatricula import gestorMatricula
from gestorEmpleado import gestorEmpleado
from gestorPrograma import gestorPrograma

def menu(g):
    print("1) Informar duracion de programa por empleado\n2) Mostrar empleados asociados a un programa\n3) Mostrar matriculas\n")
    i=int(input("Seleccione una opcion\n"))
    while i!=9:
        if i==1:
            g.informe()
        elif i==2:
            g.mostrarEmpleados()
        elif i==3:
            g.mostrar()
        
        print("1) Informar duracion de programa por empleado\n2) Mostrar empleados asociados a un programa\n3) Mostrar matriculas\n")
        i=int(input("Seleccione una opcion\n"))

if __name__=="__main__":
    gM=gestorMatricula()
    gE=gestorEmpleado()
    gP=gestorPrograma()
    gE.cargar()
    gP.cargar()
    # gE.mostrar()
    # gP.mostrar()
    gM.cargar(gE, gP)
    menu(gM)