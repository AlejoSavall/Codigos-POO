class ruta:
    __codigo:int
    __destino:str
    __distTotal:float
    __rutaAsignada:bool

    def __init__(self,cod,des,dist,ruta):
        self.__codigo=cod
        self.__destino=des
        self.__distTotal=dist
        self.__rutaAsignada=ruta

    def getCodigo(self):
        return self.__codigo
    def getDestino(self):
        return self.__destino
    def getDistTotal(self):
        return self.__distTotal
    def getRutaAsignada(self):
        return self.__rutaAsignada

    def setCodigo(self,codigo):
        self.__codigo=codigo
    def setDestino(self,destino):
        self.__destino=destino
    def setDistTotal(self,distTotal):
        self.__distTotal=distTotal
    def setRutaAsignada(self,ruta):
        self.__rutaAsignada=bool(ruta)

    def __str__(self):
        return f"Codigo: {self.__codigo}, Destino: {self.__destino}, Distancia Total: {self.__distTotal}, Ruta Asignada: {self.__rutaAsignada}"
