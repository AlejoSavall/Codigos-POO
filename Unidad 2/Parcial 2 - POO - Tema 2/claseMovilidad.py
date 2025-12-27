#Alejo Savall - 46543870 - E010-251

class movilidad:
    __patente:str
    __tipo:str
    __capacidadCar:float
    __import:float
    __marca:str
    __modelo:str

    def __init__(self,pat,tipo,cap,imp,mar,mod):
        self.__patente=pat
        self.__tipo=tipo
        self.__capacidadCar=cap
        self.__import=imp
        self.__marca=mar
        self.__modelo=mod

    def getPatente(self):
        return self.__patente
    def getTipo(self):
        return self.__tipo
    def getCapacidadCar(self):
        return self.__capacidadCar
    def getImport(self):
        return self.__import
    def getMarca(self):
        return self.__marca
    def getModelo(self):
        return self.__modelo
    


