from claseLibro import libro

class biblioteca:
    __nombre:str
    __direccion:str
    __telefono:str
    __listaLib: list

    def __init__(self,nom,dir,tel):
        self.__nombre=nom
        self.__direccion=dir
        self.__telefono=tel
        self.__listaLib=[]  

    def getNombre(self):
        return self.__nombre
    def getDireccion(self):
        return self.__direccion
    def getTelefono(self):
        return self.__telefono
    def getLista(self):
        return self.__listaLib
    
    def setNombre(self,nom):
        self.__nombre=nom
    def setDireccion(self,dir):
        self.__direccion=dir
    def setTelefono(self,tel):
        self.__telefono=tel
    def agregarLibro(self,tit,autor,lsbn,gen):
        lib=libro(tit,autor,lsbn,gen)
        self.__listaLib.append(lib)

    def agregarLibro(self,lib):
        if isinstance(lib,libro):
            self.__listaLib.append(lib)
        else:
            raise TypeError

    def eliminarLib(self):
        libro=input("Ingrese el titulo del libro que desea eliminar\n").lower()
        i=0
        band=False
        while i<len(self.__listaLib) and band==False:
            if self.__listaLib[i].getTitulo().lower()==libro:
                del self.__listaLib[i]
                band=True
                print("Libro eliminado con exito!\n")
            i+=1
        if band==False:
            print("No se ha encontrado el libro buscado!\n")

    def buscarLibro(self,lib):
        i=0
        band=False
        while i<len(self.__listaLib) and band==False:
            if self.__listaLib[i].getTitulo().lower()==lib:
                print(f"Biblioteca: {self.__nombre}\n")
                print(f"Autor: {self.__listaLib[i].getAutor()}\n")
                print(f"Genero: {self.__listaLib[i].getGenero()}\n")
                band=True
                return True
            i+=1
        if band==False:
            return False
        
    
    def mostrarLibros(self):
        for libro in self.__listaLib:
            print(f"Libro: {libro.getTitulo()}")

        