from claseTemas import tema

class materia:
    __codigo:int
    __nombre:str
    __despliegue:str
    __numA:int
    __listaTem:list

    def __init__(self,cod, nom, despl, numA):
        self.__codigo = cod
        self.__nombre = nom
        self.__despliegue = despl
        self.__numA = numA
        self.__listaTem = [] 

    def getCodigo(self):
        return self.__codigo
    def getNombre(self):
        return self.__nombre
    def getDespliegue(self):
        return self.__despliegue
    def getNumA(self):
        return self.__numA
    
    def agregarTema(self,tem,desc):
        unTema=tema(tem,desc)
        self.__listaTem.append(unTema)

    def mostrarTemas(self):
        for tema in self.__listaTem:
            print(f"Nombre: {tema.getNombre()}\n")
            print(f"Descripcion: {tema.getDescripcion()}\n")

    def buscarTema(self,tem):
        i=0
        band=False
        while i<len(self.__listaTem) and band==False:
            if tem==self.__listaTem[i].getNombre().lower():
                print(f"Nombre de la materia: {self.__nombre}")
                print(f"Año en el que se dicta: {self.__numA}")
                band=True
            i+=1
        return band
    