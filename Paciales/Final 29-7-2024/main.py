from claseLista import lista

def menu():
    print("Menu\n1- Agregar elemento al final de la lista\n2- Mostrar clientes nacionales\n3- Mostrar tipo por posicion\n4- Salir\n")

if __name__=='__main__':
    lista=lista()
    menu()
    o=int(input("Ingrese una opcion\n"))
    while(o!=4):
        if(o==1):
            lista.carga()
        elif(o==2):
            lista.buscar()
        elif(o==3):
            try:
                lista.buscarCliente()
            except IndexError:
                print("numero no valido\n")
        else:
            print(f"La opcion ingresada es incorrecta\n")
        menu()
        o=int(input("Ingrese una opcion\n"))
