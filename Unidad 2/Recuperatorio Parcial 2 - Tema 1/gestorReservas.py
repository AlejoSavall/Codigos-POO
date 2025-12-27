import csv
from claseReserva import reserva

class gestorReserva:
    __lista:list

    def __init__(self):
        self.__lista=[]

    def cargar(self):
        with open ("C:\\Users\\theal\\Desktop\\Facultad\\Segundo año\\POO\\Recuperatorio Parcial 2 - Tema 1\\Reservas.csv") as archivo:
            leer=csv.reader(archivo,delimiter=';')
            for fila in leer:
                res=reserva(int(fila[0]),fila[1],int(fila[2]),fila[3],int(fila[4]),int(fila[5]),int(fila[6]))
                self.__lista.append(res)
        archivo.close()

    def buscarReserva(self,num):
        i=0
        band=False
        while i<len(self.__lista) and not band:
            if num==self.__lista[i].getNumCab():
                band=True
            i+=1
            

