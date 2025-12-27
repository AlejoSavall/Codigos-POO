from claseJugador import jugador
from clasePartida import partida

class equipo(jugador):
    __listaHistorial:list
    __rol:str

    def __init__(self, n, j, niv,**kwargs):
        super().__init__(n, j, niv)
        self.__listaHistorial=[]
        self.__rol=kwargs['rol']

    def getRol(self):
        return self.__rol
    
    def agregarPartida(self,eq,res,dur):
        unaPartida=partida(eq,res,dur)
        self.__listaHistorial.append(unaPartida)
    
    def mostrar(self):
        print("-------------Jugador de equipo------------\n")
        print(f"Nickname: {self.getNickname()}, Juego: {self.getJuego()}, Nivel: {self.gettNivel()}, Rol: {self.__rol}")
        print("-------------------------------------\n")
        print("------------Historial de partidas------------\n")
        for part in self.__listaHistorial:
            print(f"Nombre equipo rival: {part.getNomEquipo()}, Resultado: {part.getResultado()}, Duracion: {part.getDuracion()}")
            print("-------------------------------------\n")

    def baseNivel(self):
        base=0
        if self.gettNivel().lower()=='principiante':
            base=100
        elif self.gettNivel().lower()=='intermedio':
            base=200
        elif self.gettNivel().lower()=='profesional':
            base=300
        return base
    
    def bonRol(self):
        bon=0
        if self.__rol.lower()=='lider':
            bon=100
        elif self.__rol.lower()=='atacante':
            bon=75
        elif self.__rol.lower()=='defensor':
            bon=60
        elif self.__rol.lower()=='soporte':
            bon=50
        return bon
    
    def cantVictorias(self):
        cont=0
        i=0
        while i<len(self.__listaHistorial):
            if self.__listaHistorial[i].getResultado().lower()=='victoria':
                cont+=1
            i+=1
        return cont

    def minutosJugados(self):
        i=0
        sum=0
        while i<len(self.__listaHistorial):
            sum+=self.__listaHistorial[i].getDuracion()
            i+=1
        return sum

    def puntaje(self):
        bonificacion=self.bonRol()
        baseNivel=self.baseNivel()
        cont=self.cantVictorias()
        minutos=self.minutosJugados()
        puntaje=0
        puntaje=baseNivel+(50*cont)+minutos+bonificacion
        return puntaje

    def mostrar2(self):
        print(f"Nickname: {self.getNickname()}, Tipo de jugador: Jugador de equipo, puntaje: {self.puntaje()}\n")

    def mostrarPartidas(self):
        i=0
        while i<len(self.__listaHistorial):
            print(f"Equipo rival: {self.__listaHistorial[i].getNomEquipo()}\nResultado: {self.__listaHistorial[i].getResultado()}\nDuracion: {self.__listaHistorial[i].getDuracion()}")
            i+=1
        