from claseMedios import medio

class prensa(medio):
    __periocidad:str
    __cantSec:int

    def __init__(self, nom, au,**kwargs):
        super().__init__(nom, au)
        self.__periocidad=kwargs['periocidad']
        self.__cantSec=kwargs['secciones']

    def getPeriocidad(self):
        return self.__periocidad
    def getCantSec(self):
        return self.__cantSec
    
    def setPeriocidad(self,p):
        self.__periocidad=p
    def setCantSec(self,c):
        self.__cantSec=c

    def calcularIndice(self):
        indice=0
        if self.__periocidad.lower()=='semanal':
            indice=self.getAudiencia()/(self.__cantSec*4)
        else:
            indice=self.getAudiencia()/self.__cantSec
        return indice

    def __str__(self):
        return f"Nombre: {self.getNombre()}, Audiencia: {self.getAudiencia()}, Periocidad: {self.__periocidad}, Cantidad de Secciones: {self.__cantSec}\n"