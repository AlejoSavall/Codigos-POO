from claseLibro import libro

class biblioteca:
    __nombre:str
    __direccion:str
    __telefono:str
    __listaLibros:list

    def __init__(self,nom,dir,tel):
        self.__nombre=nom
        self.__direccion=dir
        self.__telefono=tel
        self.__listaLibros=[]

    def getNom(self):
        return self.__nombre
    def getDir(self):
        return self.__direccion
    def getTel(self):
        return self.__telefono
    
    def agregarLibro(self,lib):
        self.__listaLibros.append(lib)

    def mostrarList(self):
        for lib in self.__listaLibros:
            print(f"Titulo: {lib.getTit()}")
            print(f"Autor: {lib.getAutor()}")
            print(f"LSBN: {lib.getLsbn()}")
            print(f"Genero: {lib.getGen()}")

    def eliminarLib(self,lib):
        i=0
        band=False
        while i<len(self.__listaLibros) and band==False:
            if self.__listaLibros[i].getTit().lower()==lib:
                del self.__listaLibros[i]
                print("Libro eliminado con exito\n")
                band=True
            else:
                print("El libro no se encontro\n")
            i+=1

    def buscar(self,lib):
        i=0
        band=False
        while i<len(self.__listaLibros) and band==False:
            if self.__listaLibros[i].getTit().lower()==lib:
                print(f"Nombre biblioteca: {self.__nombre}\n")
                print(f"Autor: {self.__listaLibros[i].getTit()}\n")
                print(f"Genero: {self.__listaLibros[i].getGen()}\n")
                band=True
            i+=1
        if band==False:
            print(f"En la biblioteca {self.__nombre} no se encuentra el libro ingresado\n")