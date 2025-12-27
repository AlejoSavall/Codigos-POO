class partida:
    __nomEquipo:str
    __resultado:str
    __duracion:float

    def __init__(self, eq, res, dur):
        self.__nomEquipo = eq
        self.__resultado = res
        self.__duracion = dur

    def getNomEquipo(self):
        return self.__nomEquipo
    def getResultado(self):
        return self.__resultado
    def getDuracion(self):
        return self.__duracion
    
    