class cabaña:
    __numero: int
    __cantHabitaciones: int
    __cantCamasGrandes: int
    __cantCamasChicas: int
    __importePorDia: float

    def __init__(self, num, cantHab, cantCamasG, cantCamasC, importe):
        self.__numero = num
        self.__cantHabitaciones = cantHab
        self.__cantCamasGrandes = cantCamasG
        self.__cantCamasChicas = cantCamasC
        self.__importePorDia = importe

    def getNum(self):
        return self.__numero

    def getCantHabitaciones(self):
        return self.__cantHabitaciones

    def getCantCamasGrandes(self):
        return self.__cantCamasGrandes

    def getCantCamasChicas(self):
        return self.__cantCamasChicas

    def getImportePorDia(self):
        return self.__importePorDia

    def getCapacidad(self):
        return (self.__cantCamasGrandes * 2) + self.__cantCamasChicas

    def __ge__(self, otro):
        return self.getCapacidad() >= otro