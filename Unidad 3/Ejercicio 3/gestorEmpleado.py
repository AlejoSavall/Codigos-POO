import csv
from claseEmpleado import empleado

class gestorEmpleado:
    __lista:list

    def __init__(self):
        self.__lista = []

    def cargar(self):
        archivo=open("C:\\Users\\theal\\Desktop\\Codigos POO Final\\Unidad 3\\Ejercicio 3\\empleados.csv")
        leer=csv.reader(archivo,delimiter=';')
        next(leer)
        for fila in leer:
            emp=empleado(fila[0],int(fila[1]),fila[2])
            self.__lista.append(emp)
        archivo.close()

    def buscarEmp(self,nom):
        i=0
        band=False
        while i<len(self.__lista) and band==False:
            if self.__lista[i].getNya().lower()==nom.lower():
                band=True
                return self.__lista[i]
            i+=1
    
    def mostrar(self):
        for emp in self.__lista:
            print(emp)