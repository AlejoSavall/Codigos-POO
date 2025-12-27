from clasePlanes import plan

class planTelefono(plan):
    __tipo:str
    __cantMin:int

    def __init__(self,nom,dur,cob,pre,**kwargs):
        super().__init__(nom,dur,cob,pre)
        self.__tipo=kwargs['tipo']
        self.__cantMin=kwargs['cant']
        
    def getTipo(self):
        return self.__tipo
    def getCant(self):
        return self.__cantMin
    
    def calcularPrecio(self):
        precio=0
        if self.__tipo.lower()=='internacional':
            precio=(self.getPrecio()*0.20)+self.getPrecio()
        elif self.__tipo.lower()=='locales':
            precio=self.getPrecio()-(self.getPrecio()*0.075)
        else:
            precio=self.getPrecio()
        return precio