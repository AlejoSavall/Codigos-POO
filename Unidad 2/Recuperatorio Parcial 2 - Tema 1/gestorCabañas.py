import numpy as np
from claseCabaña import cabaña
import csv

class gestorCabaña:
    __arreglo:np.ndarray
    __dimension:int
    __cantidad:int
    __incremento:int

    def __init__(self,dim=10):
        self.__cantidad=0
        self.__dimension=dim
        self.__incremento=5
        self.__arreglo=np.zeros(self.__dimension,dtype=cabaña)

    def agregar(self, unaCancha):
        if self.__cantidad==self.__dimension:
            self.__dimension += self.__incremento
            self.__arreglo.resize(self.__dimension)
        self.__arreglo[self.__cantidad] = unaCancha
        self.__cantidad += 1

    def cargar(self):
        with open ("C:\\Users\\theal\\Desktop\\Facultad\\Segundo año\\POO\\Recuperatorio Parcial 2 - Tema 1\\Cabañas.csv") as archivo:
            leer=csv.reader(archivo,delimiter=';')
            for fila in leer:
                ca=cabaña(int(fila[0]),int(fila[1]),int(fila[2]),int(fila[3]),float(fila[4]))
                self.agregar(ca)
        archivo.close() 
        
    def buscar(self,reser):
        cap=int(input("Ingrese la cantidad de huespedes:\n"))
        i=0
        while i<len(self.__arreglo):
            if self.__arreglo[i]>=cap and reser.buscarReserva(self.__arreglo[i].getNum())==False:
                print(f"La cabaña {self.__arreglo[i].getNum()} ")
            i+=1
