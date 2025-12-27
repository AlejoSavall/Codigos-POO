#Alejo Savall - 46543870 - E010-251

import csv
from claseGasto import gasto

class controladorGastos:
    __lista=list

    def __init__(self):
        self.__lista=[]

    def cargar(self):
        with open ("C:\\Users\\theal\\Desktop\\Facultad\\Segundo año\\POO\\Parcial 2 - POO - Tema 2\\gastosAbril2025.csv") as archivo:
            leer=csv.reader(archivo,delimiter=';')
            next(leer)
            for fila in leer:
                gas=gasto(fila[0],fila[1],float(fila[2]),fila[3])
                self.__lista.append(gas)
        archivo.close()


    def buscarPatente(self,pat):
        i=0
        importe=0
        print("Fecha:                   Importe:                Descripcion:\n")
        while i<len(self.__lista):
            if pat==self.__lista[i].getPatente():
                importe+=self.__lista[i].getImporte()
                print(f"{self.__lista[i].getFecha()}                {self.__lista[i].getImporte()}                {self.__lista[i].getDescripcion()}\n")        
            i+=1
        print(f"Importe total:\n{importe}\n")




    def mostrar(self):
        for i in range(len(self.__lista)):
            print("Patente: ",self.__lista[i].getPatente())
            print("Fecha: ",self.__lista[i].getFecha())
            print("Importe: ",self.__lista[i].getImporte())
            print("Descripcion: ",self.__lista[i].getDescripcion())
            print("\n")

    def buscarFecha(self):
        i=0
        sum=0
        fecha=input("Ingrese la fecha que desea buscar\n")
        while i<len(self.__lista):
            if fecha==self.__lista[i].getFecha():
                sum+=self.__lista[i].getImporte()
                print(f"Los gastos que se produjero fueron: {self.__lista[i].getImporte()}")
            i+=1
        print(f"El total fue: {sum}")

    def ordenar(self):
        self.__lista=sorted(self.__lista)

    def buscarMov(self,mov):
        fecha=input("Ingrese la fecha que desea buscar:\n")
        i=0
        band=False
        while i<len(self.__lista) and not band:
            if fecha==mov.getFecha():
                print(f"Patente:{mov.getPatente()}")
                print(f"Marca:{mov.getMarca()}")
                print(f"Modelo:{mov.getModelo()}")
                print(f"Total a pagar:{mov.getImporte()}")
                band=True
            i+=1