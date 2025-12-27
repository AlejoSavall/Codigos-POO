import csv
from claseDep import departamento

class manejador:
    __lista=list

    def __init__(self):
        self.__lista=[]

    def cargar(self):
        with open ("C:\\Users\\theal\\Desktop\\Facultad\\Segundo año\\POO\\Practica\\Ejercicio 3\\Departamentos.csv") as archivo:
            leer=csv.reader(archivo,delimiter=';')
            next(leer)
            for fila in leer:
                dep=departamento(fila[0],fila[1])
                self.__lista.append(dep)
        archivo.close() 

    def mostrarNom(self,num):
        return self.__lista[num].getNom()
    
    def buscarPos(self):
        nombre=input("Ingrese el nombre del departamento que desea buscar\n")
        band=False
        i=0
        while i<len(self.__lista) and not band:
            if self.__lista[i].getNom().lower()==nombre:
                band=True
                aux=i
            i+=1
        if band==False:
            print("Error!! No se encontro el departamento buscado\n")
            return -1
        else:
            print("Se encontro el departamento buscado\n")
            return aux