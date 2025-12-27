from claseHab import hab

class hotel:
    __nombre:str
    __direccion:str
    __telefono:str
    __listaHab:list

    def __init__(self,nom,dir,tel):
        self.__nombre=nom
        self.__direccion=dir
        self.__telefono=tel
        self.__listaHab=[]

    def getNom(self):
        return self.__nombre
    def getDir(self):
        return self.__direccion
    def getTel(self):
        return self.__telefono
    
    def mostrarList(self):
        for hab in self.__listaHab:
            print(f"Numero: {hab.getNum()}")
            print(f"Piso: {hab.getPiso()}")
            print(f"Tipo: {hab.getTipo()}")
            print(f"Precio: {hab.getPrecio()}")
            print(f"Disponibilidad: {hab.getDisp()}")
     
    def agregarHabitacion(self,num,piso,tipo,precio,disp):
        habitacion=hab(num,piso,tipo,precio,disp)
        self.__listaHab.append(habitacion)

    def verificar(self,num):
        i=0
        band=False
        while i<len(self.__listaHab) and band==False:
            if num==self.__listaHab[i].getNum():
                band=True
            i+=1
        return band
    
    def reservar(self,num):
        i=0
        disp=False
        ban=False
        while i<len(self.__listaHab) and ban==False:
            if self.__listaHab[i].getNum()==num:
                if self.__listaHab[i].getDisp()==False:
                    disp=False
                else:
                    self.__listaHab[i].setDisp(False)
                    disp=True
                ban=True
            i+=1
        return disp
    
    def liberarHab(self,num):
        i=0
        band=False
        disp=False
        while i<len(self.__listaHab) and band==False:
            if self.__listaHab[i].getNum()==num:
                if self.__listaHab[i].getDisp()==False:
                    self.__listaHab[i].setDisp(True)
                    disp=True
                else:
                    disp=False
                band=True
            i+=1
        return disp
