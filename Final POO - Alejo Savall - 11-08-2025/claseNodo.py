class nodo:
    __objeto:object
    __sig:object

    def __init__(self,obj):
        self.__objeto=obj
        self.__sig=None
    
    def getObjeto(self):
        return self.__objeto
    def getSiguiente(self):
        return self.__sig
    
    def setObjeto(self,obj):
        self.__objeto=obj
    def setSiguiente(self,sig):
        self.__sig=sig
