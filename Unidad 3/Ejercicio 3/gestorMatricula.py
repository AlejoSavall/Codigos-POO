import csv
from claseMatricula import matricula

class gestorMatricula:
    __lista:list

    def __init__(self):
        self.__lista = []

    def cargar(self,gE,gP):
        archivo=open("C:\\Users\\theal\\Desktop\\Codigos POO Final\\Unidad 3\\Ejercicio 3\\matriculas.csv")
        leer=csv.reader(archivo,delimiter=';')
        next(leer)
        for fila in leer:
            fecha=fila[0]
            nom=gE.buscarEmp(fila[1])
            pro=gP.buscarPro(fila[2])
            mat=matricula(fecha,nom,pro)
            self.__lista.append(mat)
        archivo.close()

        
    def informe(self):
        id=int(input("Ingrese el id\n"))
        i=0
        band=False
        while i<len(self.__lista):
            empl=self.__lista[i].getEmp().getId()
            if empl==id:
                prog=self.__lista[i].getPro().getNom()
                dura=self.__lista[i].getPro().getDur()
                print(f"El programa: {prog}, tiene duracion {dura}\n")
            i+=1

    def mostrar(self):
        for mat in self.__lista:
            print(mat)

    def mostrarEmpleados(self):
        programa=input("Ingrese el nombre del programa\n").lower()
        i=0
        while i<len(self.__lista):
            prog=self.__lista[i].getPro().getNom().lower()
            if prog==programa:
                nom=self.__lista[i].getEmp().getNya()
                print(f"El empleado {nom} pertecene al programa {programa}\n")
            i+=1
