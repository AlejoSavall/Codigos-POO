import csv
from claseBeca import becas

class manejadorBecas:
    __lista=list

    def __init__(self):
        self.__lista=[]

    def cargar(self):
        with open ("C:\\Users\\theal\\Desktop\\Facultad\\Segundo año\\POO\\Practica\\Ejercicio 5\\becas.csv") as archivo:
            leer=csv.reader(archivo,delimiter=';')
            next(leer)
            for fila in leer:
                man=becas(fila[0],fila[1],fila[2])
                self.__lista.append(man)
        archivo.close() 

    def mostrar(self,beneficiario):
        i=0
        band=False
        sum=0
        nombre=(input("Ingrese el tipo de beca a buscar:"))
        print(f"Los becarios asignados a la beca {nombre}")
        while i<len(self.__lista) and not band:
            if self.__lista[i].getTipo().lower()==nombre.lower():
                id_becario = self.__lista[i].getId()
                nombreBecario=beneficiario.buscarID(id_becario)
                print(f"{nombreBecario}\n")
                sum=int(self.__lista[i].getImporte())*len(nombreBecario)
                print(f"El importe del que debera disponer la beca es {sum}")
                band=True
            i+=1
        if band==False:
            print("No se encontro ese tipo de beca\n")
        


