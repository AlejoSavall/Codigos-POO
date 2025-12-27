    
class beneficiario:
    __dni:int
    __nombre:str
    __apellido:str
    __carrera:str
    __sigla_fac:str
    __anio:int
    __promedio:float
    __idBeca:int

    def __init__(self,DNI,nom,apell,car,sigla,an,prom,id):
        self.__dni=DNI
        self.__nombre=nom
        self.__apellido=apell
        self.__carrera=car
        self.__sigla_fac=sigla
        self.__anio=an
        self.__promedio=prom
        self.__idBeca=id

    def getDni(self):
        return self.__dni
    
    def getNombre(self):
        return self.__nombre

    def getApellido(self):
        return self.__apellido
    
    def getCarrera(self):
        return self.__carrera
    
    def getSigla_fac(self):
        return self.__sigla_fac
    
    def getAnio(self):
        return self.__anio
    
    def getPromedio(self):
        return self.__promedio
    
    def getID(self):
        return self.__idBeca
    
    def __gt__(self, otraFac): #ordenar
        return self.__sigla_fac>otraFac.__sigla_fac
    