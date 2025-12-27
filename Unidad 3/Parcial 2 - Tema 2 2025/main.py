from gestorMaterias import gestorMat
from claseMateria import materia

def menu():
    print("1- Agregar materia\n2- Agregar tema\n3- Listar materias por año\n4- Mostrar materia por nombre de tema\n5- Salir\n")

if __name__=='__main__':
    menu()
    i=int(input("Elija una opcion:\n"))
    g=gestorMat()
    while i!=5:
        if i==1:
            codigo=int(input("Ingrese el codigo de la materia\n"))
            nombre=input("Ingrese el nombre de la materia\n").lower()
            desp=input("Ingrese el despliegue de la materia\n").lower()
            ano=int(input("Ingrese el año en el que se dicta\n"))
            mat=materia(codigo,nombre,desp,ano)
            try:
                g.agregarMat(mat)
            except TypeError:
                print("Error de tipos\n")
            except ValueError:
                print("Error de valores\n")
        elif i==2:
            g.agregarTema()
        elif i==3:
            g.buscarMat()
        elif i==4:
            g.buscarPorTema()
        menu()
        i=int(input("Elija una opcion:\n"))
            