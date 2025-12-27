import csv
from claseBiblioteca import biblioteca
from claseLibro import libro

class gestorBiblioteca:
    __lista:list

    def __init__(self):
        self.__lista=[]

    def cargar(self):
        aux=-1
        with open ("C:\\Users\\theal\\Desktop\\Codigos POO Final\\Unidad 3\\Ejercicio 2\\Biblioteca.csv") as archivo:
            leer=csv.reader(archivo,delimiter=';')
            for fila in leer:
                if len(fila)==3:
                    nombre=fila[0]
                    direccion=fila[1]
                    telefono=fila[2]
                    nuevaBibliteca=biblioteca(nombre,direccion,telefono)
                    self.__lista.append(nuevaBibliteca) 
                    aux+=1
                else:
                    nuevolibro=libro(fila[0], fila[1], fila[2], fila[3])
                    self.__lista[aux].agregarLibro(nuevolibro)


    
    def agregarLibro1(self):
        i=0
        band=False
        biblio=input("Ingrese el nombre de la biblioteca al que desea agregar un libro\n").lower()
        while i<len(self.__lista) and band==False:
            if self.__lista[i].getNom().lower()==biblio:
                titulo=input("Ingrese el nombre del libro\n").lower()
                autor=input("Ingrese el nombre del autor\n").lower()
                lsbn=input("Ingrese el LSBN\n").lower()
                genero=input("Ingrese el genero\n").lower()
                unLibro=libro(titulo,autor,lsbn,genero)
                self.__lista[i].agregarLibro(unLibro)
                band=True
                print("Libro agregado exitosamente\n")
            else:
                print("Esa biblioteca no existe\n")
            i+=1

    def mostrar(self):
        for biblio in self.__lista:
            print(f"Nombre biblioteca: {biblio.getNom()}")
            biblio.mostrarList()

    def eliminar(self):
        i=0
        band=False
        bib=input("Ingrese el nombre de la biblioteca de la que desea eliminar un libro\n").lower()
        while i<len(self.__lista) and band==False:
            if self.__lista[i].getNom().lower()==bib:
                lib=input("Ingrese el libro que desea eliminar\n").lower()
                self.__lista[i].eliminarLib(lib)
                band=True
            else:
                print("Biblioteca no encontrada\n")
            i+=1


    def buscarLibro(self):
        i=0
        libr=input("Ingrese el nombre del libro que quiere buscar\n").lower()
        while i<len(self.__lista):
            self.__lista[i].buscar(libr)
            i+=1
