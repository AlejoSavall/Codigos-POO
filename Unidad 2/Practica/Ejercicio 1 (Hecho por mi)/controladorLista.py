from Tarjeta import TarjetaSube

class gestorTarjeta:
    __lista=list

    def __init__(self):
        self.__lista=[]

    def agregarTarjeta(self,tarjeta):
        if isinstance(tarjeta,TarjetaSube):
            self.__lista.append(tarjeta)
        else:
            print("No es valido!\n")
    
    def recorrer(self):
        print("Tarjetas con saldo negativo:\n")
        for tarjeta in self.__lista:
            if tarjeta.getSaldo()<0:
                print(f"{tarjeta.getNumero()}\n")

    def busqueda(self,tarj):
        band=False
        i=0
        while i < len(self.__lista) and band==False:
            if tarj==self.__lista[i].getNumero():
                print(f"{self.__lista[i].getSaldo()}")
                band=True
            i+=1
        if band==False:
            print("No existe la tarjeta ingresada\n")
                