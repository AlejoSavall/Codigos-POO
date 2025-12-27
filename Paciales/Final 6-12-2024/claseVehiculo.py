import abc

class vehiculo(abc.ABC):
    __matricula:str
    __modelo:str
    __costoxKm:float
    __cantDias:int

    def __init__(self,mat,mod,costo,cantDias):
        self.__matricula=mat
        self.__modelo=mod
        self.__costoxKm=costo
        self.__cantDias=cantDias  

    def getMatricula(self):
        return self.__matricula
    def getModelo(self):
        return self.__modelo
    def getCostoxKm(self):
        return self.__costoxKm
    def getCantDias(self):
        return self.__cantDias

    def setMatricula(self,mat):
        self.__matricula=mat
    def setModelo(self,mod):
        self.__modelo=mod
    def setCostoxKm(self,costo):
        self.__costoxKm=costo
    def setCantDias(self,cantDias):
        self.__cantDias=cantDias

    @abc.abstractmethod
    def mostrar(self):
        pass

    @abc.abstractmethod
    def calcularImp(self):
        pass