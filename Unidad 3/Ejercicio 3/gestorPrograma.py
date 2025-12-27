import csv
from clasePrograma import programa

class gestorPrograma:
    __lista:list

    def __init__(self):
        self.__lista = []

    def cargar(self):
        archivo=open("C:\\Users\\theal\\Desktop\\Codigos POO Final\\Unidad 3\\Ejercicio 3\\programas.csv")
        leer=csv.reader(archivo,delimiter=';')
        next(leer)
        for fila in leer:
            pro=programa(fila[0],fila[1],fila[2])
            self.__lista.append(pro)
        archivo.close()

    def buscarPro(self,pro):
        i=0
        band=False
        while i<len(self.__lista) and band==False:
            if self.__lista[i].getNom().lower()==pro.lower():
                band=True
                return self.__lista[i]
            i+=1
    
    def mostrar(self):
        for pro in self.__lista:
            print(pro)
        