import numpy as np
from manejadorDep import manejador

class accidente:
    __tabla:np.ndarray

    def __init__(self):
        self.__tabla=np.zeros([19,12],dtype=int)

    def registrar(self):
        dep=int(input("Ingrese el numero de departamento\n"))
        while dep!=0:
            mes=int(input("Ingrese el numero del mes\n"))
            acc=int(input("Ingrese la cantidad de accidentes\n"))
            self.__tabla[dep-1,mes-1]+=acc     
            print("------------------------------------------------\n")
            dep=int(input("Ingrese el numero de departamento (0 para finalizar)\n"))
    
    def mostrar(self,man,f=18):
        xmes=int(input("Ingrese el mes que desea ver:\n"))
        i=0

        for i in range(f):
            print(f"El nombre del departamento es:{man.mostrarNom(i)}\n")
            print(f"El numero de accidentes es: {self.__tabla[i][xmes-1]}\n")

    def maximo(self,man, f=18):
        mes=int(input("Ingrese el numero de mes a buscar\n"))
        i=0
        max=0
        aux=0
        for i in range(f):
            if self.__tabla[i][mes-1]>max:
                max=self.__tabla[i][mes-1]
                aux=i
        print(f"El nombre del departamento con mayor accidentes es:{man.mostrarNom(aux)}\n")
        print(f"El numero de accidentes es: {self.__tabla[aux][mes-1]}\n")

    def buscarNom(self, aux, c=11):
        i=0
        sum=0
        band=False
        for i in range(c):
            sum+=self.__tabla[aux][i]
            band=True
        if band==True:
            print(f"La cantidad de accidentes totales del departamento es: {sum}\n")
