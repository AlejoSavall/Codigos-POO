class TarjetaSube:
    __saldo: float
    __numero: int

    def __init__(self, sal, nro):
        self.__saldo=sal
        self.__numero=nro

    def getnumero(self):
        return self.__numero
    
    def __str__(self):
        return "Saldo $ : {} - Numero de tarjeta: {}\n".format(self.__saldo, self.__numero)
    
    def ConsultarSaldo(self):
        return self.__saldo
    
    def CargarSaldo(self):
        pass

    def pagarPasaje(self):
        pass
