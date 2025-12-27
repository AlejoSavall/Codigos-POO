from claseCanchas import cancha
import csv
import numpy as np

class gestorCancha:
    __arreglo:np.ndarray
    __dimension:int
    __incremento:int
    __cantidad:int

    def __init__(self,dim=6):
        self.__cantidad=0
        self.__dimension=dim
        self.__incremento=3
        self.__arreglo=np.empty(self.__dimension,dtype=cancha)

    def agregar(self, unaCancha):
        if self.__cantidad==self.__dimension:
            self.__dimension += self.__incremento
            self.__arreglo.resize(self.__dimension)
        self.__arreglo[self.__cantidad] = unaCancha
        self.__cantidad += 1

    def cargar(self):
        with open ("C:\\Users\\theal\\Desktop\\Facultad\\Segundo año\\POO\\Recuperatorio Parcial 2 - Tema 2\\Canchas.csv") as archivo:
            leer=csv.reader(archivo,delimiter=';')
            for fila in leer:
                ca=cancha(fila[0],fila[1],int(fila[2]))
                self.agregar(ca)
        archivo.close() 

    def mostrar(self):
        for i in range(self.__cantidad):
            print("ID: ",self.__arreglo[i].getId())
            print("Tipo: ",self.__arreglo[i].getTipo())
            print("Importe por hora: ",self.__arreglo[i].getImporte())
            print("\n")
    
    def buscarImp(self,num):
        i=0
        while i<len(self.__arreglo):
            if self.__arreglo[i].getId()==num:
                return self.__arreglo[i].getImporte()
            i+=1

    