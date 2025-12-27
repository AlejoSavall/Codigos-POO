class hab:
    __numero:int
    __piso:int
    __tipo:str
    __precio:float
    __disponibilidad:bool

    def __init__(self,num,piso,tip,pre,disp):
        self.__numero=num
        self.__piso=piso
        self.__tipo=tip
        self.__precio=pre
        self.__disponibilidad=disp

    def getNum(self):
        return self.__numero
    def getPiso(self):
        return self.__piso
    def getTipo(self):
        return self.__tipo
    def getPrecio(self):
        return self.__precio
    def getDisp(self):
        return self.__disponibilidad
    
    def setDisp(self,disp):
        self.__disponibilidad=disp
    

