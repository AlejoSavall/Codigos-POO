from claseTramos import tramo
import csv

class manejadorTramos:
    __listaTramos:list

    def __init__(self):
        self.__listaTramos=[]

    def cargar(self):
        with open('C:\\Users\\theal\\Desktop\\Codigos POO Final\\Paciales\\Parcial Unidad 2 - Tema 1\\tramos.csv') as archivo:
            leer=csv.reader(archivo,delimiter=';')
            next(leer)
            for fila in leer:
                col=tramo(fila[0],fila[1], float(fila[2]), fila[3])
                self.__listaTramos.append(col)
            archivo.close()

    def buscarPatente(self,pat):
        i=0
        while i<len(self.__listaTramos):
            if self.__listaTramos[i].getPatenteCol()==pat:
                print(f"Ciudad origen: {self.__listaTramos[i].getCiudadOri()}")
                print(f"Ciudad destino: {self.__listaTramos[i].getCiudadDest()}")
                print(f"Distancia recorrida: {self.__listaTramos[i].getDistancia()}")
                print("----------------------------------------------------------\n")
            i+=1

    def mostrarTra(self):
        for tramo in self.__listaTramos:
            print(tramo)

    def calcular(self,pat):
        i=0
        combustible=0
        kmtotal=0
        while i<len(self.__listaTramos):
            if self.__listaTramos[i].getPatenteCol()==pat:
                kmtotal+=self.__listaTramos[i].getDistancia()
                
            i+=1
        combustible=(35/100)*kmtotal
        print(f"Datos del colectivo con patente {pat}\n")
        print(f"KM recorridos totales: {kmtotal}")
        print(f"Combustible gastado: {combustible}")
        print("-------------------------------------------\n")