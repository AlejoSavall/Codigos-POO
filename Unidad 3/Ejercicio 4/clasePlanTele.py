from clasePlanes import plan

class planTelevision(plan):
    __cantProgNac:int
    __cantProgInter:int

    def __init__(self,nom,dur,cob,pre,**kwargs):
        super().__init__(nom,dur,cob,pre)
        self.__cantProgNac=kwargs['cantNac']
        self.__cantProgInter=kwargs['cantInter']

    def getCantNac(self):
        return self.__cantProgNac
    def getCantInter(self):
        return self.__cantProgInter
    
    def calcularPrecio(self):
        if self.__cantProgInter>10:
            precio=(self.getPrecio()*0.15)+self.getPrecio()
        else:
            precio=self.getPrecio()
        return precio
