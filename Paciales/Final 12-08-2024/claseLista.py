from clasePaciente import paciente
from clasePacienteAmbulatorio import pacienteAmbulatorio
from clasePacienteHospitalizado import pacienteHospitalizado
import csv
from claseNodo import nodo

class lista:
    __comienzo:nodo

    def __init__(self):
        self.__comienzo=None


    def agregarFinal(self,obj):
        nodo1=nodo(obj)
        if self.__comienzo==None:
            nodo1.setSig(self.__comienzo)
            self.__comienzo=nodo1
        else:
            anterior=None
            actual=self.__comienzo
            while actual:
                anterior=actual
                actual=actual.getSig()
            nodo1.setSig(actual)
            anterior.setSig(nodo1)

    def cargar(self):
        with open ("C:\\Users\\theal\\Desktop\\Codigos POO Final\\Paciales\\Final 12-08-2024\\pacientes.csv") as archivo:
            leer=csv.reader(archivo,delimiter=',')
            for fila in leer:
                if fila[0]=='P':
                    paci=paciente(fila[1],fila[2],fila[3],int(fila[4]))
                    self.agregarFinal(paci)
                elif fila[0]=='O':
                    paci=pacienteAmbulatorio(fila[1],fila[2],fila[3],int(fila[4]),hist=fila[5],alergias=fila[6],obra=fila[7])
                    self.agregarFinal(paci)
                else:
                    paci=pacienteHospitalizado(fila[1],fila[2],fila[3],int(fila[4]),num=int(fila[5]),fecha=fila[6],diag=fila[7],cantDias=int(fila[8]),importe=float(fila[9]))
                    self.agregarFinal(paci)
            archivo.close()

    def mostrar(self):
        actual=self.__comienzo
        while actual:
            print(actual.getObjeto())
            actual=actual.getSig()

    def contar(self):
        aux=self.__comienzo
        cont=0
        cont1=0
        while aux:
            a=aux.getObjeto()
            if isinstance(a,pacienteHospitalizado):
                if a.getDiagnostico().lower()=='neumonia':
                    cont+=1
            elif isinstance(a,pacienteAmbulatorio):
                cont1+=1
            aux=aux.getSig()
        print(f"La cantidad de paciente hospitalizados cuyo diagnostico es neumonia es {cont}")
        print(f"La cantidad de paciente ambulatorios que posee la clinica es {cont1}")

    def mostrarCobrar(self):
        aux=self.__comienzo
        while aux:
            a=aux.getObjeto()
            print(f"El importe a cobrar al paciente {a.getNom()} es: {a.calcularImporte()}")
            aux=aux.getSig()

    def longitudLista(self):
        i=0
        aux=self.__comienzo
        while aux:
            i+=1
            aux=aux.getSig()
        return i

    def buscarPos(self):
        i=self.longitudLista()
        print(f"La clinica tiene {i} pacientes registrados\n")
        pos=int(input("Ingrese un numero entero\n"))
        if pos<1 or pos>i:
            raise IndexError
        c=1
        aux=self.__comienzo
        while c!=pos:
            aux=aux.getSig()
            c+=1
        if isinstance(aux.getObjeto(),pacienteAmbulatorio):
            print(f"El paciente en la posicion {pos} es un paciente ambulatorio, nombre: {aux.getObjeto().getNom()}\n")
        elif isinstance(aux.getObjeto(),pacienteHospitalizado):
            print(f"El paciente en la posicion {pos} es un paciente hospitalizado, nombre: {aux.getObjeto().getNom()}\n")
        else:
            print(f"El paciente en la posicion {pos} es un paciente normal, nombre: {aux.getObjeto().getNom()}\n")

    def nuevoValor(self,num):
        paciente.setValor(num)
        
