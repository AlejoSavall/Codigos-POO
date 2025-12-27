import abc

class plan(abc.ABC):
    __nombre:str
    __duracion:int
    __cobertura:str
    __precio:float

    def __init__(self,nom,dur,cob,pre):
        self.__nombre=nom
        self.__duracion=dur
        self.__cobertura=cob
        self.__precio=pre

    def getNom(self):
        return self.__nombre
    def getDur(self):
        return self.__duracion
    def getCob(self):
        return self.__cobertura
    def getPrecio(self):
        return self.__precio
    
    @abc.abstractmethod
    def calcularPrecio(self):
        pass

    def mostrarPlan(self):
        print(f"Tipo: {self.__class__.__name__}\nCompañia: {self.__nombre}\nDuracion: {self.__duracion}\nCobertura: {self.__cobertura}\nPrecio: {self.calcularPrecio()}\n")