class TarjetaSube:
    __saldo:float
    __numero:int
    
    def __init__ (self, sal, num):
        self.__saldo= sal
        self.__numero=num
    
    def getSaldo(self):
        return self.__saldo
    
    def getNumero(self):
        return self.__numero
    
    def setSaldo(self,sal):
        self.__saldo=sal

    def setNumero(self,num):
        self.__numero=num

    def cargar_saldo(self,imp):
        if imp>=0:
            self.__saldo+=imp
        else:
            print("Ingrese un importe valido\n")

    def pagar_pasaje(self,imp):
        if self.__saldo>=imp:
            print("Pasaje pagado con exito\n")
            self.__saldo-=imp
            print(f"Saldo restante: {self.__saldo}\n")
        else:
            x=self.__saldo-imp
            print(f"Saldo insuficiente: {x}\n")


