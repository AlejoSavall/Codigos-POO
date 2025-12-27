class alquiler:
    __nombre=str
    __idCancha=int
    __horaInicio=str
    __minuto:str
    __duracion=int

    def __init__(self,nombre,idCancha,horaInicio,min,duracion):
        self.__nombre=nombre
        self.__idCancha=idCancha
        self.__horaInicio=horaInicio
        self.__minuto=min
        self.__duracion=duracion

    def getNombre(self):
        return self.__nombre
    
    def getIdCancha(self):
        return self.__idCancha
    
    def getHoraInicio(self):
        return self.__horaInicio
    
    def getMinuto(self):
        return self.__minuto
    
    def getDuracion(self):
        return self.__duracion

    def gt(self, otro):
        band=False
        if self.hora == otro.gethora():
            band= self.minuto > otro.getmin()
        else:
            band=self.__hora > otro.gethora()
        return  band
    