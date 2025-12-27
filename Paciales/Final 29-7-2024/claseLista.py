from claseNodo import nodo
from claseClienteNacional import clienteNacional
from claseClienteLocal import clienteLocal

class lista:
    __comienzo: nodo

    def __init__(self):
        self.__comienzo=None

    def agregarFinal(self,cliente): #Cliente es el objeto
        nodo1=nodo(cliente)
        if self.__comienzo == None:
            nodo1.setSiguiente(self.__comienzo)
            self.__comienzo = nodo1
        else:
            anterior = None
            actual =self.__comienzo
            while actual:
                anterior=actual
                actual=actual.getSiguiente()
            nodo1.setSiguiente(actual)
            anterior.setSiguiente(nodo1)

    def buscar(self):
        aux=self.__comienzo
        while aux!=None:
            a=aux.getObjeto()
            if isinstance(a,clienteNacional):
                print(f"Nombre: {a.getNom()}\n")
                print(f"Provincia: {a.getProvincia}\n")
            aux=aux.getSiguiente()

    def contarPosiciones(self):
        i=0
        aux=self.__comienzo
        while aux!=None:
            i+=1
            aux=aux.getSiguiente()
        return i

    def buscarCliente(self):
        i=self.contarPosiciones()
        print(f"La lista tiene {i} elementos\n")
        pos=int(input("Ingrese una posicion\n"))
        c=0
        aux=self.__comienzo
        while c!=i:
            aux=aux.getSiguiente()
            c+=1
        if isinstance(i,clienteNacional):
            print(f"El cliente en la posicion {i} es Nacional\n")
        else:
            print(f"El cliente en la posicion {i} es local\n")

    def carga(self):
        i=int(input("Ingrese el tipo de cliente:\n1- Local\n2- Nacional\n"))
        if i==1:
            nom=input("Ingrese el nombre:\n")
            ape=input("Ingrese el apellido:\n")
            mail=input("Ingrese el email:\n")
            contra=input("Ingrese la contrasenia:\n")
            dir=input("Ingrese la direccion postal:\n")
            tel=input("Ingrese el telefono:\n")
            cli=clienteLocal(nom, ape, mail, contra, dir, tel)
            self.agregarFinal(cli)
        elif i==2:
            nom=input("Ingrese el nombre:\n")
            ape=input("Ingrese el apellido:\n")
            mail=input("Ingrese el email:\n")
            contra=input("Ingrese la contrasenia:\n")
            dir=input("Ingrese la direccion postal:\n")
            tel=input("Ingrese el telefono:\n")
            provi=input("Ingrese la provincia:\n")
            loc=input("Ingrese la localidad:\n")
            cod=input("Ingrese el codigo postal:\n")
            cli=clienteNacional(nom, ape, mail, contra, dir, tel, prov=provi, local=loc, cp=cod)
            self.agregarFinal(cli)
        else:
            print("numero no valido\n")