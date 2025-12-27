class tramo:
    __ciudadOri:str
    __ciudadDest:str
    __distancia:float
    __patenteCol:str

    def __init__(self,cO, cD, dist, pat):
        self.__ciudadOri = cO
        self.__ciudadDest = cD
        self.__distancia = dist
        self.__patenteCol = pat

    def getCiudadOri(self):
        return self.__ciudadOri
    def getCiudadDest(self):
        return self.__ciudadDest
    def getDistancia(self):
        return self.__distancia
    def getPatenteCol(self):
        return self.__patenteCol
    
    def setCiudadOri(self, cO):
        self.__ciudadOri = cO
    def setCiudadDest(self, cD):
        self.__ciudadDest = cD
    def setDistancia(self, dist):
        self.__distancia = dist
    def setPatenteCol(self, pat):
        self.__patenteCol = pat

    def __str__(self):
        return f"Tramo de {self.__ciudadOri} a {self.__ciudadDest}, Distancia: {self.__distancia} km, Colectivo: {self.__patenteCol}"