import abc

class medio(abc.ABC):
    __nombre:str
    __audiencia:int

    def __init__(self,nom,au):
        self.__nombre=nom
        self.__audiencia=au

    def getNombre(self):
        return self.__nombre
    def getAudiencia(self):
        return self.__audiencia
    
    def setNombre(self,n):
        self.__nombre=n
    def setAudiencia(self,a):
        self.__audiencia=a


    @abc.abstractmethod
    def calcularIndice(self):
        pass

    def __str__(self):
        return f"Nombre: {self.__nombre}, Audiencia: {self.__audiencia}\n"