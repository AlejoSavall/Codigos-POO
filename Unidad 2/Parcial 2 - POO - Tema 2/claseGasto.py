#Alejo Savall - 46543870 - E010-251

class gasto:
    __patente:str
    __fecha:str
    __importe:float
    __descripcion:str

    def __init__(self,pat,fecha,importe,desc):
        self.__patente=pat
        self.__fecha=fecha
        self.__importe=importe
        self.__descripcion=desc

    def getPatente(self):
        return self.__patente
    def getFecha(self):
        return self.__fecha
    def getImporte(self):
        return self.__importe
    def getDescripcion(self):
        return self.__descripcion
    
    def __lt__(self, otro):
        if self.__fecha == otro.getFecha():
            return self.__patente < otro.getPatente()
        return self.__fecha < otro.getFecha()
