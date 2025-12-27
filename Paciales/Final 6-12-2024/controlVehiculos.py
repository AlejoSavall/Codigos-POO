from claseAutomovil import automovil
from claseCamion import camion

class gestorVehiculo:
    __listaVehiculo:list

    def __init__(self):
        self.__listaVehiculo=[]
        
    def agregarVehiculo(self,gr):
        tipo=input("Ingrese el tipo de vehiculo que desea agregar\n").lower()
        if tipo=='automovil':
            mat=input("Ingrese matrícula: \n")
            mod=input("Ingrese modelo: \n")
            costo=float(input("Ingrese costo por km: \n"))
            cantDias=int(input("Ingrese cantidad de días: \n"))
            pajeroMax=int(input("Ingrese número máximo de pasajeros: \n"))
            cantidadPajeros=int(input("Ingrese cantidad de pasajeros que viajan: \n"))
            veh=automovil(mat, mod, costo, cantDias, NumPasajeros=pajeroMax, cantidadPasajeros=cantidadPajeros)
            self.__listaVehiculo.append(veh)
            print("Automovil añadido con exito\n")
        elif tipo=='camion':
            mat1=input("Ingrese matrícula: \n")
            mod1=input("Ingrese modelo: \n")
            costo1=float(input("Ingrese costo por km: \n"))
            cantDias1=int(input("Ingrese cantidad de días: \n"))
            capacMax=float(input("Ingrese la capacidad maxima del camion: \n"))
            capacReal=float(input("Ingrese la capacidad real del camion:\n"))
            ruta=gr.buscarRuta(mat1)
            cami=camion(mat1,mod1,costo1,cantDias1,capacidadMax=capacMax, capacidadTrans=capacReal )
            cami.agregarRuta(ruta)
            self.__listaVehiculo.append(cami)
            print("Camion añadido con exito\n")
        else:
            print("Ese tipo de vehiculo no existe\n")

    def mostrar(self):
        for lista in self.__listaVehiculo:
            lista.mostrar()

    def buscarPatente(self):
        pate=input("Ingrese la patente de un automovil\n").lower()
        i=0
        band=False
        while i<len(self.__listaVehiculo) and band==False:
            if self.__listaVehiculo[i].getMatricula().lower()==pate:
                self.__listaVehiculo[i].mostrar()
                band=True
            i+=1
        if band==False:
            raise Exception
        
    def mostrarFinal(self):
        i=0
        while i<len(self.__listaVehiculo):
            print(f"Matricula: {self.__listaVehiculo[i].getMatricula()}\nModelo: {self.__listaVehiculo[i].getModelo()}\nCosto del alquiler: {self.__listaVehiculo[i].calcularImp()}")
            i+=1