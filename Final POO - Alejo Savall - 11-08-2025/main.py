from claseLista import lista
from claseJugadorIndividual import individual

def menu(g):
    print("1) Mostrar lista\n2) Comparar puntajes\n3) Mostrar jugadores\n4) Buscar por nick\n5) Agregar jugador individual\n")
    i=int(input("Seleccione una opcion\n"))
    while i!=6:
        if i==1:
            g.mostrar()
        elif i==2:
            pun=float(input("Ingrese el puntaje minimo\n"))
            g.listarPuntaje(pun)
        elif i==3:
            g.mostrar2()
        elif i==4:
            try:
                g.buscarNick()
            except:
                print("Ese jugador no existe\n")
        elif i==5:
            try:
                nick=input("Ingrese el nick del jugador\n")
                juego=input("Ingrese el juego del jugador\n")
                nivel=input("Ingrese el nivel del jugador\n")
                modalidad=input("Ingrese la modalidad del jugador\n")
                torneos=int(input("Ingrese la cantidad de torneos ganados\n"))
                medida=float(input("Ingrese la medida del jugador\n"))
                unIndividual=individual(nick,juego,nivel,modalidad=modalidad,torneosGanados=torneos,medida=medida)
                pos=int(input("Ingrese la posicion para insertar el jugador\n")) 
                g.insertarPos(unIndividual,pos,nick)
            except IndexError:
                print("La posición ingresada no es válida. No se pudo insertar el jugador\n")
            except ValueError:
                print("Nickname repetido, intente con otro nickname")
        print("1) Mostrar lista\n2) Comparar puntajes\n3) Mostrar jugadores\n4) Buscar por nick\n5) Agregar jugador individual\n")
        i=int(input("Seleccione una opcion\n"))

if __name__=='__main__':
    g=lista()
    g.agregarJugador()
    g.agregarPartida()
    menu(g)