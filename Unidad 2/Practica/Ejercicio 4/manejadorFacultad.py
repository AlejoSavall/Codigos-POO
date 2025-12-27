import csv
import numpy as np 
from claseFacu import facultad

class manejadorFacu:
    __arreglo2:np.ndarray
    __cantidad:int
    __dimension:int
    __incremento:int

    def __init__(self,dim=5):
        self.__cantidad=0
        self.__dimension=dim
        self.__incremento=3
        self.__arreglo2=np.empty(self.__dimension,dtype=facultad)

    def agregar(self, f):
        if self.__cantidad==self.__dimension:
            self.__dimension += self.__incremento
            self.__arreglo2.resize(self.__dimension)
        self.__arreglo2[self.__cantidad] = f
        self.__cantidad += 1
    
    def cargar(self):
        with open ("C:\\Users\\theal\\Desktop\\Facultad\\Segundo año\\POO\\Practica\\Ejercicio 4\\Facultades.csv") as archivo:
            leer=csv.reader(archivo,delimiter=';')
            next(leer)
            for fila in leer:
                facu=facultad(fila[0],fila[1],fila[2],fila[3],fila[4])
                self.agregar(facu)
        archivo.close() 

    def busCod(self, cod):
        i=0
        band=False
        while i<len(self.__arreglo2) and not band:
            if cod==self.__arreglo2[i].getCodFacultad():
                band=True
                return self.__arreglo2[i].getNombre()
            else:
                i+=1  
            if band==False:
                print("No existe el codigo\n")
        

