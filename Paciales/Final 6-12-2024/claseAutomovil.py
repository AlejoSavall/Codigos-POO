from claseVehiculo import vehiculo

class automovil(vehiculo):
    __NumPasajeros:int
    __cantidadPasajeros:int

    def __init__(self, mat, mod, costo, cantDias, **kwargs):
        super().__init__(mat, mod, costo, cantDias)
        self.__NumPasajeros=kwargs['NumPasajeros']
        self.__cantidadPasajeros=kwargs['cantidadPasajeros']

    def getNumPasajeros(self):
        return self.__NumPasajeros
    def getCantidadPasajeros(self):
        return self.__cantidadPasajeros

    def setNumPasajeros(self,NumPasajeros):
        self.__NumPasajeros=NumPasajeros
    def setCantidadPasajeros(self,cantidadPasajeros):
        self.__cantidadPasajeros=cantidadPasajeros

    def mostrar(self):
        print(f"Matricula: {self.getMatricula()}, Modelo: {self.getModelo()}, Costo por Km: {self.getCostoxKm()}, Cantidad de Dias: {self.getCantDias()}, Numero de Pasajeros: {self.__NumPasajeros}, Cantidad de Pasajeros: {self.__cantidadPasajeros}")
    
    def calcularImp(self):
        precio=(self.getCantDias()*self.getCostoxKm())+(5000*self.__cantidadPasajeros)
        return precio