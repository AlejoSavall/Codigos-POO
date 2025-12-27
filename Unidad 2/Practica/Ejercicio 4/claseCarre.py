class carrera:
    __codCarre:int
    __nombre:str
    __fecha:int
    __duracion:int
    __titulo:str
    __codigoFac:int

    def __init__(self,codCarre,nombre,fecha,duracion,titulo,codigoFac):
        self.__codCarre=codCarre
        self.__nombre=nombre
        self.__fecha=fecha
        self.__duracion=duracion
        self.__titulo=titulo
        self.__codigoFac=codigoFac
    
    def getCodCarre(self):
        return self.__codCarre
    def getNombre(self):
        return self.__nombre
    def getFecha(self):
        return self.__fecha
    def getDuracion(self):
        return self.__duracion
    def getTitulo(self):
        return self.__titulo
    def getCodigoFac(self):
        return self.__codigoFac
    