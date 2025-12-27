from claseLista import lista
from clasePaciente import paciente

def menu(g):
    print("1) Mostrar lista\n2) Contar\n3) Mostrar importe a cobrar\n4) Mostrar por indice\n5) Cambiar valor de consulta\n6) Salir")
    i=int(input("Seleccione una opcion\n"))
    while i!=6:
        if i==1:
            g.mostrar()
        elif i==2:
            g.contar()
        elif i==3:
            g.mostrarCobrar()
        elif i==4:
            try:
                g.buscarPos()
            except IndexError:
                print("Índice fuera de rango\n")
        elif i==5:
            num=int(input("Ingrese un nuevo valor de consulta\n"))
            g.nuevoValor(num)
        print("1) Mostrar lista\n2) Contar\n3) Mostrar importe a cobrar\n4) Mostrar por indice\n5) Cambiar valor de consulta\n6) Salir")
        i=int(input("Seleccione una opcion\n"))

if __name__=="__main__":
    g=lista()
    g.cargar()
    menu(g)