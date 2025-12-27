class nodo:
    __cliente: object
    __sig: object
    def __init__(self, cliente):
        self.__cliente=cliente
        self.__sig=None
    def setSiguiente(self, siguiente):
        self.__sig=siguiente
    def getSiguiente(self):
        return self.__sig
    def getCliente(self):
        return self.__cliente
    def setCliente(self, cliente):
        self.__cliente=cliente