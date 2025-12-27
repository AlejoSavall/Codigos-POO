from claseVehiculo import vehiculo

class camion(vehiculo):
    __capacidadMax:float
    __cantidadTrans:float
    __rutas:list

    def __init__(self, mat, mod, costo, cantDias,**kwargs):
        super().__init__(mat, mod, costo, cantDias)
        self.__capacidadMax=kwargs['capacidadMax']
        self.__cantidadTrans=kwargs['capacidadTrans']
        self.__rutas=[]

    def getCapacidadMax(self):
        return self.__capacidadMax
    def getCantidadTrans(self):
        return self.__cantidadTrans
    def getRutas(self):
        return self.__rutas

    def setCapacidadMax(self,capacidadMax):
        self.__capacidadMax=capacidadMax
    def setCantidadTrans(self,cantidadTrans):
        self.__cantidadTrans=cantidadTrans
    def setRutas(self,rutas):
        self.__rutas=rutas

    def agregarRuta(self,ruta):
        self.__rutas.append(ruta)

    def mostrar(self):
        i=0
        print(f"Matricula: {self.getMatricula()}, Modelo: {self.getModelo()}, Costo por Km: {self.getCostoxKm()}, Cantidad de Dias: {self.getCantDias()}, Capacidad Maxima: {self.__capacidadMax}, Cantidad de Transporte: {self.__cantidadTrans}")
        while i<len(self.__rutas):
            print(f"Rutas: {self.__rutas[i]}")
            i+=1

    def calcularImp(self):
        if self.__cantidadTrans>4500:
            precio=(self.getCantDias()*self.getCostoxKm())*1.05
        elif self.__cantidadTrans<4500:
            precio=(self.getCantDias()*self.getCostoxKm())*1.02
        return precio