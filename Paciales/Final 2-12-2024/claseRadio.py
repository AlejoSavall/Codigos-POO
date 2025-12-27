from claseMedios import medio
from clasePrograma import programa

class radio(medio):
    __frecuencia:str
    __listaProgramacion:list

    def __init__(self, nom, au,**kwargs):
        super().__init__(nom, au)
        self.__frecuencia=kwargs['frecuencia']
        self.__listaProgramacion=[]

    def getFrecuencia(self):
        return self.__frecuencia
    def getListaProgramacion(self):
        return self.__listaProgramacion
    
    def setFrecuencia(self, f):
        self.__frecuencia = f
    def setListaProgramacion(self, lp):
        self.__listaProgramacion = lp

    def agregarPrograma(self,nombre, horaInicio, horaFin):
        nuevoPrograma= programa(nombre, horaInicio, horaFin)
        self.__listaProgramacion.append(nuevoPrograma)

    def mostrarP(self):
        for progra in self.__listaProgramacion:
            print(progra)

    def buscarProg(self,prog):
        i=0
        band=False
        while i<len(self.__listaProgramacion) and band==False:
            if self.__listaProgramacion[i].getNombre().lower()==prog.lower():
                band=True
                print(f"Nombre del medio: {self.getNombre()}\nFrecuencia: {self.__frecuencia}\nHorario de inicio: {self.__listaProgramacion[i].getHrInicio()}\n")
            i+=1
        return band

    def calcularIndice(self):
        indice=self.getAudiencia()/len(self.__listaProgramacion)
        return indice

    def __str__(self):
        return f"Nombre: {self.getNombre()}, Audiencia: {self.getAudiencia()}, Frecuencia: {self.__frecuencia}\n"