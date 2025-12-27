from claseAlquiler import alquiler
import csv
 
class gestorAlquiler:
    __lista=list

    def __init__(self):
        self.__lista=[]

    def cargar(self):
        with open ("C:\\Users\\theal\\Desktop\\Facultad\\Segundo año\\POO\\Recuperatorio Parcial 2 - Tema 2\\Alquiler.csv") as archivo:
            leer=csv.reader(archivo,delimiter=';')
            for fila in leer:
                alq=alquiler(fila[0],fila[1],fila[2],fila[3],int(fila[4]))
                self.__lista.append(alq)
        archivo.close()


    def formato(self,a):
        sum=0
        self.__lista=sorted(self.__lista)
        print("Hora    Id de Cancha   Duracion alquiler  Importe por hora   Importe alquiler\n")
        for i in range(len(self.__lista)):
            horas=self.__lista[i].getDuracion()/60
            imp=a.buscarImp(self.__lista[i].getIdCancha())
            total=horas*imp
            print(f"{self.__lista[i].getHoraInicio()}:{self.__lista[i].getMinuto()}         {self.__lista[i].getIdCancha()}             {horas}                 {imp}              {total}\n")
            sum=sum+total
        print(f"Total recaudado: {sum}")

    def mostrarTotal(self):
        i=0
        sum=0
        id=input("Ingrese el identificador de una cancha para ver cuanto estuvo alquilada:")
        while i<len(self.__lista):
            if id.lower()==self.__lista[i].getIdCancha().lower():
                sum+=self.__lista[i].getDuracion()
            i+=1
        print(f"La cantidad de minutos que fue alquilada la cancha {id} es {sum}\n")