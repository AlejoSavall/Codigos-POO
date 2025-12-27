#Alejo Savall - 46543870 - E010-251

from claseMovilidad import movilidad
import csv
import numpy as np

class controladorMovilidad:
    __arreglo:np.ndarray
    __dimension:int
    __incremento:int
    __cantidad:int

    def __init__(self):
        self.__cantidad=0
        self.__dimension=0
        self.__incremento=2
        self.__arreglo=np.empty([0],dtype=movilidad)

    def agregar(self, unaMovilidad):
        if self.__cantidad==self.__dimension:
            self.__dimension += self.__incremento
            self.__arreglo.resize(self.__dimension)
        self.__arreglo[self.__cantidad] = unaMovilidad
        self.__cantidad += 1

    def cargar(self):
        with open ("C:\\Users\\theal\\Desktop\\Facultad\\Segundo año\\POO\\Parcial 2 - POO - Tema 2\\movilidades.csv") as archivo: 
            leer=csv.reader(archivo,delimiter=';')
            next(leer)
            for fila in leer:
                mov=movilidad(fila[0],fila[1],int(fila[2]),fila[3],fila[4],fila[5])
                self.agregar(mov)
        archivo.close() 

    def mostrar(self):
        for i in range(self.__cantidad):
            print("Patente: ",self.__arreglo[i].getPatente())
            print("Tipo: ",self.__arreglo[i].getTipo())
            print("Capacidad de carga: ",self.__arreglo[i].getCapacidadCar())
            print("Importe: ",self.__arreglo[i].getImport())
            print("Marca: ",self.__arreglo[i].getMarca())
            print("Modelo: ",self.__arreglo[i].getModelo())
            print("\n")

    def buscar(self,gasto):
        pat=input("Ingrese la patente que desea buscar:\n")
        i=0
        band=False
        while i<len(self.__arreglo) and not band:
            if pat==self.__arreglo[i].getPatente():
                print(f"Patente:{self.__arreglo[i].getPatente()}       Tipo:{self.__arreglo[i].getTipo()}         Capacidad:{self.__arreglo[i].getCapacidadCar()}\n")
                print(f"Importe Mensual:{self.__arreglo[i].getImport()}          Marca:{self.__arreglo[i].getMarca()}        Modelo:{self.__arreglo[i].getModelo()}\n")
                gasto.buscarPatente(pat)
                band==True
            i+=1        
        if band==False:
            print("No existe la patente ingresada\n")


            