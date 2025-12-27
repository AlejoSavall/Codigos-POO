class reserva:
    __numRes:int
    __nombre:str
    __numCab:int
    __fecha:str
    __cantHue:int
    __cantDias:int
    __importe:float

    def __init__(self,num,nom,numCab,fecha,cantHue,cantDias,importe):
        self.__numRes=num
        self.__nombre=nom
        self.__numCab=numCab
        self.__fecha=fecha
        self.__cantHue=cantHue
        self.__cantDias=cantDias
        self.__importe=importe

    def getNum(self):
        return self.__numRes
    
    def getNom(self):
        return self.__nombre
    
    def getNumCab(self):
        return self.__numCab
    
    def getFecha(self):
        return self.__fecha
    
    def getCantHue(self):
        return self.__cantHue
    
    def getCantDias(self):
        return self.__cantDias
    
    def getImporte(self):
        return self.__importe




