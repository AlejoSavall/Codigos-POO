from claseClienteLocal import clienteLocal

class clienteNacional(clienteLocal):
    __provincia:str
    __localidad:str
    __cp:int

    def __init__(self,nom,ape,email,cont,dp,tel,**kwargs):
        super().__init__(nom,ape,email,cont,dp,tel)
        self.__provincia=kwargs['prov']
        self.__localidad=kwargs['local']
        self.__cp=kwargs['cp']

    def getProvincia(self):
        return self.__provincia
    def getLocalidad(self):
        return self.__localidad
    def getCp(self):
        return self.__cp
    
    def setProvincia(self,prov):
        self.__provincia=prov
    def setLocalidad(self,local):
        self.__localidad=local
    def setCp(self,cp):
        self.__cp=cp