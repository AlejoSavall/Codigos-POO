from claseJugador import jugador

class individual(jugador):
    __modalidad:str
    __torneosGanados:int
    __medida:float

    def __init__(self, n, j, niv,**kwargs):
        super().__init__(n, j, niv)
        self.__modalidad=kwargs['modalidad']
        self.__torneosGanados=kwargs['torneosGanados']
        self.__medida=kwargs['medida']

    def getModalidad(self):
        return self.__modalidad
    def getTorneos(self):
        return self.__torneosGanados
    def getMedida(self):
        return self.__medida
    
    # 

    def mostrar(self):
        print("---------Jugador individual-------------\n")
        print(f"Nickname: {self.getNickname()}, Juego: {self.getJuego()}, Nivel: {self.gettNivel()}, Modalidad: {self.__modalidad}, Torneos Ganados: {self.__torneosGanados}, Medida: {self.__medida}")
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

    def puntaje(self):
        baseNivel=self.baseNivel()
        puntaje=0
        puntaje=baseNivel+(self.__torneosGanados*50)+(self.__medida*2)
        return puntaje
    
    def mostrar2(self):
        print(f"Nickname: {self.getNickname()}, Tipo de jugador: Individual, puntaje: {self.puntaje()}\n")