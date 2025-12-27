import numpy as np
from claseColectivos import colectivo
import csv

class manejadorColectivo:
    __arreglo:np.ndarray
    __incremento:int
    __dimension:int
    __cantidad:int

    def __init__(self):
        self.__incremento=2
        self.__dimension=4
        self.__cantidad=0
        self.__arreglo=np.empty(self.__dimension,dtype=colectivo)

    def agregar(self,col):
        if self.__cantidad == self.__dimension:
            self.__dimension+=self.__incremento
            nuevoArreglo = np.zeros(self.__dimension, dtype=col)
            nuevoArreglo[:self.__cantidad] = self.__arreglo
            self.__arreglo = nuevoArreglo
        self.__arreglo[self.__cantidad] = col
        self.__cantidad += 1

    def cargar(self):
        with open('C:\\Users\\theal\\Desktop\\Codigos POO Final\\Paciales\\Parcial Unidad 2 - Tema 1\\colectivos.csv') as archivo:
            leer=csv.reader(archivo,delimiter=';')
            next(leer)
            for fila in leer:
                col=colectivo(fila[0],fila[1], int(fila[2]), float(fila[3]), int(fila[4]))
                self.agregar(col)
            archivo.close()

    def buscarChofer(self,gt):
        dni=int(input("Ingrese el dni del chofer a buscar\n"))
        i=0                       
        while i<len(self.__arreglo):
            if self.__arreglo[i].getDni()==dni:
                patente=self.__arreglo[i].getPatente()
                gt.buscarPatente(patente)
            i+=1

    def mostrarCol(self):
        for i in range(self.__cantidad):
            print(self.__arreglo[i])

    def kilometros(self,gt):
        i=0
        while i<len(self.__arreglo):
            pat=self.__arreglo[i].getPatente()
            gt.calcular(pat)
            i+=1

        