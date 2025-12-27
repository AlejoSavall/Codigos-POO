class colectivo:
    __patente:str
    __marca:str
    __modelo:str
    __capacidad:float
    __dni:int
    __consumoProm=35

    def __init__(self,pa,ma,mo,cap,dni):
        self.__patente=pa
        self.__marca=ma
        self.__modelo=mo
        self.__capacidad=cap
        self.__dni=dni

    def getPatente(self):
        return self.__patente
    def getMarca(self):
        return self.__marca
    def getModelo(self):
        return self.__modelo
    def getCapacidad(self):
        return self.__capacidad
    def getDni(self):
        return self.__dni
    def getConsumoProm(self):
        return self.__consumoProm

    def setPatente(self,pa):
        self.__patente=pa
    def setMarca(self,ma):
        self.__marca=ma
    def setModelo(self,mo):
        self.__modelo=mo
    def setCapacidad(self,cap):
        self.__capacidad=cap
    def setDni(self,dni):
        self.__dni=dni

    def __str__(self):
        return f"Colectivo {self.__patente}: {self.__marca} {self.__modelo}, Capacidad: {self.__capacidad}, DNI: {self.__dni}, Consumo Promedio: {self.__consumoProm}"