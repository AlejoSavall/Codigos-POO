import csv
from claseRutas import ruta

class gestorRuta:
    __listaRuta:list

    def __init__(self):
        self.__listaRuta=[]

    def cargarCSV(self):
        with open ("C:\\Users\\theal\\Desktop\\Codigos POO Final\\Paciales\\Final 6-12-2024\\Rutas.csv") as archivo:
            leer=csv.reader(archivo,delimiter=';')
            next(leer)
            for fila in leer:
                if fila[3]=='FALSO':
                    band=False
                else:
                    band=True
                unaRuta=ruta(int(fila[0]),fila[1],float(fila[2]),band)
                self.__listaRuta.append(unaRuta)
            archivo.close()

    def buscarRuta(self,mat):
        codi=int(input(f"Ingrese el codigo de ruta que desea asignarle al camion con patente: {mat}:\n"))
        i=0
        band=False
        while i<len(self.__listaRuta) and band==False:
            if self.__listaRuta[i].getCodigo()==codi:
                if self.__listaRuta[i].getRutaAsignada()==False:
                    self.__listaRuta[i].setRutaAsignada(True)
                    rutaAsignada=self.__listaRuta[i]
                    band=True
                else:
                    raise IOError
            i+=1
        if band==False:
            raise IndexError
        return rutaAsignada
            
                        
    def mostrarRutas(self):
        for ruta in self.__listaRuta:
            print(ruta)