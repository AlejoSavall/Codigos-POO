import abc

class jugador(abc.ABC):
    __nickname:str
    __juego:str
    __nivel:str
    __pais='Argentina'

    def __init__(self,n,j,niv):
        self.__nickname=n
        self.__juego=j
        self.__nivel=niv

    def getNickname(self):
        return self.__nickname
    def getJuego(self):
        return self.__juego
    def gettNivel(self):
        return self.__nivel
    

    @abc.abstractmethod
    def mostrar(self):
        pass

    @abc.abstractmethod
    def baseNivel(self):
        pass

    @abc.abstractmethod
    def puntaje(self):
        pass

    @abc.abstractmethod
    def mostrar2(self):
        pass