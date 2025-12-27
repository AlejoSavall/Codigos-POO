import csv
from clasePlanTelefono import planTelefono
from clasePlanTele import planTelevision

class gestorPlan:
    __listaPlanes:list

    def __init__(self):
        self.__listaPlanes=[]

    def cargar(self):
        with open ("C:\\Users\\theal\\Desktop\\Codigos POO Final\\Unidad 3\\Ejercicio 4\\planes.csv") as archivo:
            leer=csv.reader(archivo,delimiter=';')
            next(leer)
            for fila in leer:
                if fila[0]=='M':
                    telefonia=planTelefono(fila[1], int(fila[2]),fila[3],float(fila[4]),tipo=fila[5],cant=int(fila[6]))
                    self.__listaPlanes.append(telefonia)
                else:
                    television=planTelevision(fila[1], int(fila[2]),fila[3],float(fila[4]),cantNac=int(fila[5]),cantInter=int(fila[6]))
                    self.__listaPlanes.append(television)
            archivo.close()

    def buscarPorIndice(self):
        i=int(input("Ingrese un numero para buscar en la lista de planes\n"))
        try:
            if isinstance(self.__listaPlanes[i-1],planTelefono):
                print(f"El plan de la posicion {i} es de telofonia\n")
            elif isinstance(self.__listaPlanes[i-1],planTelevision):
                print(f"El plan de la posicion {i} es de television\n")
            else:
                print("Tipo no reconocido\n")
        except IndexError:
            print(f"Ingrese un numero valido, la lista tiene {len(self.__listaPlanes)} planes\n")

    def contar(self):
        cobertura=input("Ingrese la cobertura que desea contar\n").lower()
        i=0
        cont=0
        while i<len(self.__listaPlanes):
            if cobertura in self.__listaPlanes[i].getCob().lower():
                cont+=1
            i+=1
        print(f"La cantidad de planes con la cobertura {cobertura} son: {cont}")

    def canalesInter(self):
        canales=int(input("Ingrese una cantidad de canales internacionales\n"))
        i=0
        while i<len(self.__listaPlanes):
            if isinstance(self.__listaPlanes[i],planTelevision):
                if canales<=self.__listaPlanes[i].getCantInter():
                    print(f"La compañia que ofrece igual o mas cantidad de programas que los ingresados es: {self.__listaPlanes[i].getNom()}\n")
            i+=1
        if i==len(self.__listaPlanes):
            print("No se encontraron compañias con una cantidad mayor o igual de canales de los ingresados\n")
        
    def mostrar(self):
        for plan in self.__listaPlanes:
            plan.mostrarPlan()
        