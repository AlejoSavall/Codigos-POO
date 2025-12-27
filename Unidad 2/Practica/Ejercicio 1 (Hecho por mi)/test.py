from Tarjeta import TarjetaSube
from controladorLista import gestorTarjeta

def testeo():
    lista=gestorTarjeta()
    for i in range(3):
        numero=int(input("Ingrese el numero de su tarjeta\n"))
        saldo=float(input(f"Ingrese el saldo de su tarjeta: {numero}\n"))
        tarjeta=TarjetaSube(saldo,numero)
        importe=float(input("Ingrese el importe que desee cargar\n"))
        tarjeta.cargar_saldo(importe)
        print(f"Saldo Actual:{tarjeta.getSaldo()}\n")
        imp=float(input("Ingrese el valor del pasaje\n"))
        tarjeta.pagar_pasaje(imp)
        lista.agregarTarjeta(tarjeta)
    lista.recorrer()
    num=int(input("Ingrese el numero de tarjeta que desea buscar\n"))
    lista.busqueda(num)
        
