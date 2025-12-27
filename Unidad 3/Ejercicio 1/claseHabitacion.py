class habitacion:
    __numero:int
    __piso:int
    __tipo:str
    __precioN:float
    __disp:bool

    def __init__(self,num, piso, tipo, precioN, disp):
        self.__numero = num
        self.__piso = piso
        self.__tipo = tipo
        self.__precioN = precioN
        self.__disp = disp
    def getNumero(self):
        return self.__numero
    def getPiso(self):
        return self.__piso
    def getTipo(self):
        return self.__tipo
    def getPrecioN(self):
        return self.__precioN
    def getDisp(self):
        return self.__disp
    def setNumero(self, num):
        self.__numero = num
    def setPiso(self, piso):
        self.__piso = piso
    def setTipo(self, tipo):
        self.__tipo = tipo
    def setPrecioN(self, precioN):
        self.__precioN = precioN
    def setDisp(self, disp):
        self.__disp = disp
        