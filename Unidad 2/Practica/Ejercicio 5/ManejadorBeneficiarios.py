import csv
from claseBeneficiarios import beneficiario

class manejadorBene:
    __lista=list

    def __init__(self):
        self.__lista=[]

    def cargar(self):
        with open ("C:\\Users\\theal\\Desktop\\Facultad\\Segundo año\\POO\\Practica\\Ejercicio 5\\beneficiarios.csv") as archivo:
            leer=csv.reader(archivo,delimiter=';')
            next(leer)
            for fila in leer:
                bene=beneficiario(fila[0],fila[1],fila[2],fila[3],fila[4],fila[5],int(fila[6]),fila[7])
                self.__lista.append(bene)
        archivo.close()
    
    def mostrarLista(self):
        i=0
        while i<len(self.__lista):
            print(f"Dni:{self.__lista[i].getDni()}\nNombre:{self.__lista[i].getNombre()}\nApellido:{self.__lista[i].getApellido()}\nCarrera:{self.__lista[i].getCarrera()}\nSigla facultad:{self.__lista[i].getSigla_fac()}\nAnio:{self.__lista[i].getAnio()}")
            i+=1


    def buscarID(self,id):
        i=0
        nombres=[]
        while i<len(self.__lista) :
            if id==self.__lista[i].getID():
                nombres.append(self.__lista[i].getNombre().lower())
            i+=1
        return nombres
    
    def contarBecas(self):
        dni=input("Ingrese el DNI que desea buscar\n")
        i=0
        band=False
        cont=0
        while i<len(self.__lista):
            if dni==(self.__lista[i].getDni()):
                cont+=1
                band=True
                aux=i
            i+=1
        if cont>=2:
            print(f"El nombre y apellido del DNI {dni} es:\nNombre:{self.__lista[aux].getNombre()}\nApellido:{self.__lista[aux].getApellido()}\nTiene {cont} becas asignadas\n")
        else:
            print("Solo tiene una beca asignada\n")
        if band==False:
            print("Error!! No se encontro el DNI ingresado")    
        
    def ordenar(self):
        self.__lista=sorted(self.__lista)
    
    def listar(self):
        i=0
        while i<len(self.__lista):
            if self.__lista[i].getPromedio()>8:
                if self.__lista[i].getID()!=4:
                    print(f"Nombre: {self.__lista[i].getNombre()}\n")
                    print(f"Apellido: {self.__lista[i].getApellido()}\n")
                    print(f"Promedio: {self.__lista[i].getPromedio()}\n")
                    print("--------------------------------\n")
            i+=1
                    
