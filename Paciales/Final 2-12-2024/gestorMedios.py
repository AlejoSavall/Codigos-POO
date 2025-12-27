from claseMedios import medio
from clasePrensa import prensa
from claseRadio import radio
from clasePrograma import programa
import csv
from datetime import datetime

class gestorMedio:
    __listaMedios:list

    def __init__(self):
        self.__listaMedios=[]

    def cargarProgramas(self):
        with open ("C:\\Users\\theal\\Desktop\\Codigos POO Final\\Paciales\\Final 2-12-2024\\Programas.csv") as archivo:
            leer=csv.reader(archivo,delimiter=',')
            for fila in leer:
                i=0
                band=False
                nombre=fila[1]
                horaInicio=fila[2]
                horaFin=fila[3]
                while i<len(self.__listaMedios) and band==False:
                    if isinstance(self.__listaMedios[i], radio) and self.__listaMedios[i].getFrecuencia().lower()==fila[0].lower():
                        self.__listaMedios[i].agregarPrograma(nombre,horaInicio,horaFin)
                        band=True
                    i+=1
            archivo.close()
    
    def cargarMedios(self):
        with open ("C:\\Users\\theal\Desktop\\Codigos POO Final\\Paciales\\Final 2-12-2024\\Medios.csv") as archivo:
            leer=csv.reader(archivo,delimiter=',')
            for fila in leer:
                if fila[0].lower()=='p':
                    nuevaPresa=prensa(fila[1],int(fila[2]),periocidad=fila[3],secciones=int(fila[4]))
                    self.__listaMedios.append(nuevaPresa)
                elif fila[0].lower()=='r':
                    nuevaRadio=radio(fila[1],int(fila[2]),frecuencia=fila[3])
                    self.__listaMedios.append(nuevaRadio)
            archivo.close()

    def mostrar(self):
        for medio in self.__listaMedios:
            print(medio)
            if isinstance(medio,radio):
                print("Programacion:\n")
                medio.mostrarP()
            print("--------------------------------------------------\n")

    def agregarMedio(self):
        tipo=input("Ingrese el tipo de medio que desea ingresar (Radio/Prensa)\n").lower()
        nombre=input("Ingrese el nombre del medio\n")
        audiencia=int(input("Ingrese la audiencia del medio\n"))
        if tipo=='prensa':
            periocidad=input("Ingrese la periocidad (semanal/mensual)\n")
            cant=int(input("Ingrese cantidad de secciones\n"))
            nuevaPrensa=prensa(nombre,audiencia,periocidad,cant)
            self.__listaMedios.append(nuevaPrensa)
        else:
            frec=input("Ingrese la frecuencia\n").lower()
            i=0
            band=False
            while i<len(self.__listaMedios)and band==False:
                if isinstance(self.__listaMedios[i],radio) and frec==self.__listaMedios[i].getFrecuencia().lower():
                    band=True
                    raise IOError
                i+=1
            nuevoRadio=radio(nombre,audiencia,frecuencia=frec)
            nom=input("Ingrese el nombre del programa (fin para finalizar)\n").lower()
            while nom!='fin':
                horaI=input("Ingrese la hora de inicio con formato 'hh:mm'\n")
                HoraIDate = datetime.strptime(horaI, "%H:%M")
                horaF=input("Ingrese la hora de fin con formato 'hh:mm'\n")
                HoraFDate = datetime.strptime(horaF, "%H:%M")
                nuevoRadio.agregarPrograma(nom,HoraIDate,HoraFDate)
                nom=input("Ingrese el nombre del programa (fin para finalizar)\n").lower()
            self.__listaMedios.append(nuevoRadio)    

    def buscar(self):
        i=0
        band=False
        prog=input("Ingrese el nombre del programa a buscar\n")
        while i<len(self.__listaMedios) and band==False:
            if isinstance(self.__listaMedios[i],radio):
                if self.__listaMedios[i].buscarProg(prog)==True:
                    band=True
            i+=1
        if band==False:
            raise Exception
            
    def mostrarM(self):
        i=0
        while i<len(self.__listaMedios):
            print(f"Nombre: {self.__listaMedios[i].getNombre()}\n")
            print(f"Audiencia estimada: {self.__listaMedios[i].getAudiencia()}")
            print(f"Indice: {self.__listaMedios[i].calcularIndice()}")
            print("--------------------------------------------------\n")
            i+=1
