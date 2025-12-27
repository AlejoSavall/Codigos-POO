from controlRutas import gestorRuta
from controlVehiculos import gestorVehiculo

def menu(gr,gV):
    print(("1) Agregar vehiculo\n2) Mostrar Rutas\n3) Mostrar vehiculos\n4) Buscar por patente\n5) Mostrar costo final\n6) Salir\n"))
    i=int(input("Ingrese una opcion: "))
    while i!=6:    
        if i==1:
            try:
                gV.agregarVehiculo(gr)
            except IndexError:
                print("Error de indice\n")
            except IOError:
                print("Ruta ya asignada\n")
        elif i==2:
            gR.mostrarRutas()
        elif i==3:
            gV.mostrar()
        elif i==4:
            gV.buscarPatente()
        elif i==5:
            gV.mostrarFinal()
        print(("1) Agregar vehiculo\n2) Mostrar Rutas\n3) Mostrar vehiculos\n4) Buscar por patente\n5) Mostrar costo final\n6) Salir\n"))
        i=int(input("Ingrese una opcion: "))

if __name__=='__main__':
    gR=gestorRuta()
    gR.cargarCSV()
    gV=gestorVehiculo()
    menu(gR,gV)
