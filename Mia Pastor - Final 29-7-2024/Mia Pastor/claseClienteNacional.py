from claseCliente import cliente

class clienteNacional(cliente):
    __prov: str
    __local: str
    __cod: int

    def __init__(self, na, m, c, d, t, **kwargs):
        super().__init__(na, m, c, d, t)
        self.__prov=kwargs['provincia']
        self.__local=kwargs['localidad']
        self.__cod=kwargs['codigo']

    def getProv(self):
        return self.__prov
    
    def getLocal(self):
        return self.__local
    
    def getCod(self):
        return self.__cod
    
    def mostrar(self):
        print(f"Nombre y Apellido: {self.getNomyAp()}\nProvincia: {self.getProv()}\n")