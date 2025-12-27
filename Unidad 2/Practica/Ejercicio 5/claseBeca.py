class becas:
    __idBeca:int
    __tipo:str
    __importe:float

    def __init__(self,id,tip,imp):
        self.__idBeca=id
        self.__tipo=tip
        self.__importe=imp
    
    def getId(self):
        return self.__idBeca

    def getTipo(self):
        return self.__tipo
    
    def getImporte(self):
        return self.__importe
    
    def setId(self,id):
        self.__idBeca=id

    def setTipo(self,tip):
        self.__tipo=tip

    def setImporte(self,imp):
        self.__importe=imp
    