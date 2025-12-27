import csv
from claseHotel import hotel

class gestorHotel:
    __lista:list

    def __init__(self):
        self.__lista=[]

    def cargar(self):
        aux=-1
        with open ("C:\\Users\\theal\\Desktop\\Codigos POO Final\\Unidad 3\\Ejercicio 1\\Hoteles.csv") as archivo:
            leer=csv.reader(archivo,delimiter=';')
            for fila in leer:
                if len(fila)==3:
                    nombre=fila[0]
                    direccion=fila[1]
                    telefono=int(fila[2])
                    nuevoHotel=hotel(nombre, direccion, telefono)
                    self.__lista.append(nuevoHotel) 
                    aux+=1
                else:
                    self.__lista[aux].agregarHabitacion(int(fila[0]), int(fila[1]), fila[2], float(fila[3]), fila[4])


    def agregar(self):
        i=0
        band=False
        hot=input("Ingrese el nombre del hotel al que desea añadir una habitacion\n").lower()
        while i<len(self.__lista) and band==False:
            if hot==self.__lista[i].getNom().lower():
                num=int(input("Ingrese el numero de la habitacion\n"))
                if self.__lista[i].verificar(num)==True:
                    print("El numero de habitacion ingresado ya existe\n")
                else:
                    piso=int(input("Ingrese el numero de piso de la habitacion\n"))
                    tipo=input("Ingrese el tipo de la habitacion\n")
                    precio=float(input("Ingrese el precio por noche de la habitacion\n"))
                    disp=input("Ingrese la disponibilidad de la habitacion\n").lower()
                    if disp=="disponible":
                        dispo=True
                    else:
                        dispo=False
                    self.__lista[i].agregarHabitacion(num,piso,tipo,precio,dispo)
                    print("¡Habitacion agregada con exito!\n")
            else:
                print("Nombre de hotel no encontrado\n")
                band=True
            i+=1


    def reserva(self):
        i=0
        band=False
        while i<len(self.__lista) and band==False:
            hotel=input("Ingrese el nombre del hotel en el que desea reservar\n").lower()
            if hotel==self.__lista[i].getNom().lower():
                numero=int(input("Ingrese el numero de habitacion que desea reservar\n"))
                if self.__lista[i].reservar(numero)==True:
                    print("¡Reserva realizada con exito!\n")
                else:
                    print("¡Error! ¡La habitacion que selecciono ya se encuentra reservada!\n")
            else:
                print("¡Error! Nombre de hotel no encontrado\n")
                band=True
            i+=1


    def mostrar(self):
        for i in range(len(self.__lista)):
            print(self.__lista[i].getNom())
            self.__lista[i].mostrarList()


    def liberar(self):
        i=0
        band=False
        while i<len(self.__lista) and band==False:
            hote=input("Ingrese el nombre del hotel del que desea liberar una habitacion\n").lower()
            if self.__lista[i].getNom().lower()==hote:
                num=int(input("Ingrese el numero de la habitacion que desea liberar\n"))
                if self.__lista[i].liberarHab(num)==True:
                    print("Habitacion liberado con exito!\n")
                else:
                    print("La habitacion ingresada ya se encuentra liberada\n")
                band=True
            else:
                print("¡Error! Nombre de hotel no encontrado\n")
            i+=1
