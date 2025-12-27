from claseNodo import nodo
from claseJugadorEquipo import equipo
from claseJugadorIndividual import individual
from claseJugador import jugador
import csv

class lista:
    __comienzo:nodo

    def __init__(self):
        self.__comienzo=None

    def agregarCabeza(self,objeto):
        nodo1=nodo(objeto)
        nodo1.setSiguiente(self.__comienzo)
        self.__comienzo=nodo1

    def agregarJugador(self):
        with open ("C:\\Users\\Alejo\\Desktop\\final poo\\Jugadores.csv") as archivo:
            leer=csv.reader(archivo,delimiter=';')
            next(leer)
            for fila in leer:
                if fila[0].lower()=='i':
                    unIndividual=individual(fila[1],fila[2],fila[3],modalidad=fila[4],torneosGanados=int(fila[5]),medida=float(fila[6]))
                    self.agregarCabeza(unIndividual)
                elif fila[0].lower()=='e':
                    unEquipo=equipo(fila[1],fila[2],fila[3],rol=fila[4])
                    self.agregarCabeza(unEquipo)
            archivo.close()

    def agregarPartida(self):
        with open ("C:\\Users\\Alejo\\Desktop\\final poo\\Partidas.csv") as archivo:
            leer=csv.reader(archivo,delimiter=';')
            next(leer)
            for fila in leer:
                actual=self.__comienzo
                while actual:
                    objeto=actual.getObjeto()
                    if isinstance(objeto,equipo):
                        if actual.getObjeto().getNickname()==fila[0]:
                            equipoRival=fila[1]
                            res=fila[2]
                            dur=float(fila[3])
                            actual.getObjeto().agregarPartida(equipoRival,res,dur)
                    actual=actual.getSiguiente()
            archivo.close()
    
    def mostrar(self):
        actual=self.__comienzo
        while actual:
            actual.getObjeto().mostrar()
            actual=actual.getSiguiente()

    def listarPuntaje(self,pun):
        actual=self.__comienzo
        while actual:
            if actual.getObjeto().puntaje()>=pun:
                print(f"Nickname: {actual.getObjeto().getNickname()}")
            actual=actual.getSiguiente()
    
    def mostrar2(self):
        actual=self.__comienzo
        while actual:
            actual.getObjeto().mostrar2()
            actual=actual.getSiguiente()
        

    def buscarNick(self):
        actual=self.__comienzo
        nick=input("Ingrese el nickname a buscar\n")
        while actual:
            if actual.getObjeto().getNickname().lower()==nick.lower():
                if isinstance(actual.getObjeto(),equipo):
                    print(f"Rol de equipo: {actual.getObjeto().getRol()}\nPuntaje: {actual.getObjeto().puntaje()}\n")
                    print("----------------Partidas----------------\n")
                    actual.getObjeto().mostrarPartidas()
                    print("----------------------------------\n")
            if actual.getObjeto().getNickname().lower()!=nick.lower():
                raise ValueError
            actual=actual.getSiguiente()
            
                    
    def cantElementos(self):
        cont=0
        actual=self.__comienzo
        while actual:
            cont+=1
            actual=actual.getSiguiente()
        return cont
        
    def insertarPos(self,jug,pos,nick):
        cont=0
        actual=self.__comienzo
        cantElementos=self.cantElementos()
        print(f"La lista tiene {cantElementos} elementos\n")
        if nick.lower()==actual.getObjeto().getNickname().lower():
            raise ValueError
        if pos>0 and pos<cantElementos:
                pos-=1
                while cont<pos:
                    actual=actual.getSiguiente()
                    cont+=1
                actual.setObjeto(jug) 
                print("Objeto agregado\n")
        else:
            raise IndexError
    