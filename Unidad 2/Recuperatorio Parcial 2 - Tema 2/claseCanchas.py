class cancha:
    __identificador:int
    __tipo:str
    __importeHora:float

    def __init__(self,id,tipo,imp):
        self.__identificador=id
        self.__tipo=tipo
        self.__importeHora=imp

    def getId(self):
        return self.__identificador
    
    def getTipo(self):
        return self.__tipo
    
    def getImporte(self):
        return self.__importeHora