from tarjetasube import TarjetaSube

def Test():
    for i in range(3):
        saldo=float(input("Ingrese saldo de la tarjeta SUBE: \n"))
        numero=int(input("Ingrese numero de la tarjeta SUBE:\n"))
        tarjeta=TarjetaSube(saldo,numero)
        print(tarjeta)
        tarjeta.ConsultarSaldo()