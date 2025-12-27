import csv
import numpy as np 
from claseCarre import carrera

class manejadorCarre:
    __arreglo:np.ndarray
    __cantidad:int
    __dimension:int
    __incremento:int

    def __init__(self,dim=39):
        self.__cantidad=0
        self.__dimension=dim
        self.__incremento=13
        self.__arreglo=np.empty(self.__dimension,dtype=carrera)

    def agregar(self, f):
        if self.__cantidad==self.__dimension:
            self.__dimension += self.__incremento
            self.__arreglo.resize(self.__dimension)
        self.__arreglo[self.__cantidad] = f
        self.__cantidad += 1
    
    def cargar(self):
        with open ("C:\\Users\\theal\\Desktop\\Facultad\\Segundo año\\POO\\Practica\\Ejercicio 4\\Carreras.csv") as archivo:
            leer=csv.reader(archivo,delimiter=';')
            next(leer)
            for fila in leer:
                carre=carrera(int(fila[0]),fila[1],fila[2],fila[3],fila[4],int(fila[5]))
                self.agregar(carre)
        archivo.close() 

    def buscarNom(self,fac):
        i=0
        nomb=input("Ingrese el nombre de la carrera que desea buscar\n")
        band=False
        while i<len(self.__arreglo) and not band:
            if self.__arreglo[i].getNombre().lower()==nomb.lower():
                codFac=fac.busCod(self.__arreglo[i].getCodigoFac())
                print(f"La carrera {nomb} se dicta en la facultad {codFac}")
            else:
                i+=1
        if band==False:
            print("No se encontro la carrera")