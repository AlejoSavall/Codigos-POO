from claseNodo import nodo
from claseCliente import cliente
from claseClienteNacional import clienteNacional

class lista:
    __comienzo: nodo
    __actual: nodo
    __tope: int
    __indice: int

    def __init__(self):
        self.__comienzo=None
        self.__actual=None
        self.__tope=0
        self.__indice=0

    def __iter__(self):
        return self
    
    def __next__(self):
        if self.__indice==self.__tope:
            self.__actual=self.__comienzo
            self.__indice=0
            raise StopIteration
        else:
            self.__indice+=1
            dato=self.__actual.getCliente()
            self.__actual=self.__actual.getSiguiente()
            return dato
        
    def agregarFinal(self, objeto):
        nodo1=nodo(objeto)
        if self.__comienzo==None:
            nodo1.setSiguiente(self.__comienzo)
            self.__comienzo=nodo1
            self.__actual=nodo1
            self.__tope+=1
        else:
            anterior=None
            actual=self.__comienzo
            while actual:
                anterior=actual
                actual=actual.getSiguiente()
            nodo1.setSiguiente(actual)
            anterior.setSiguiente(nodo1)
            self.__tope+=1

    def carga(self):
        i=int(input("Ingrese el tipo de cliente:\n1- Local\n2- Nacional\n"))
        if i==1:
            nomyap=input("Ingrese el nombre y apellido:\n")
            mail=input("Ingrese el email:\n")
            contra=input("Ingrese la contrasenia:\n")
            dir=input("Ingrese la direccion postal:\n")
            tel=input("Ingrese el telefono:\n")
            cli=cliente(nomyap, mail, contra, dir, tel)
            self.agregarFinal(cli)
        elif i==2:
            nomyap=input("Ingrese el nombre y apellido:\n")
            mail=input("Ingrese el email:\n")
            contra=input("Ingrese la contrasenia:\n")
            dir=input("Ingrese la direccion postal:\n")
            tel=input("Ingrese el telefono:\n")
            prov=input("Ingrese la provincia:\n")
            loc=input("Ingrese la localidad:\n")
            cod=input("Ingrese el codigo postal:\n")
            cli=clienteNacional(nomyap, mail, contra, dir, tel, provincia=prov, localidad=loc, codigo=cod)
            self.agregarFinal(cli)
        else:
            print("numero no valido\n")

    def mostrarNacionales(self):
        aux=self.__comienzo
        print("Los clientes nacionales son:\n")
        while aux is not None:
            if isinstance(aux.getCliente(), clienteNacional) == True:
                aux.getCliente().mostrar()
                print("-------")
            aux=aux.getSiguiente()

    def longitud(self):
        cant=0
        aux=self.__comienzo
        while aux!=None:
            cant+=1
            aux=aux.getSiguiente()
        return cant

    def pos(self):
        cant=self.longitud()
        i=int(input(f"La lista posee {cant} elementos, elegir un numero del 1 al {cant}: \n"))
        i=i-1
        if i<0 or i>cant-1:
            raise IndexError
        c=0
        aux=self.__comienzo
        while c!=i:
            aux=aux.getSiguiente()
            c+=1
        if(isinstance(aux.getCliente(), clienteNacional)):
            print(f"El cliente numero {i+1} es cliente nacional\n")
        elif(isinstance(aux.getCliente(), cliente)):
            print(f"El cliente numero {i+1} es cliente local\n")
        else:
            print("tipo no reconocido\n")
