from datetime import datetime


class programa():
    __nombre:str
    __hrInicio:datetime
    __hrFin:datetime

    def __init__(self,nom,hrInicio,hrFin):
        self.__nombre=nom
        self.__hrInicio=hrInicio
        self.__hrFin=hrFin

    def getNombre(self):
        return self.__nombre
    def getHrInicio(self):
        return self.__hrInicio
    def getHrFin(self):
        return self.__hrFin

    def setNombre(self, nom):
        self.__nombre = nom
    def setHrInicio(self, hrInicio):
        self.__hrInicio = hrInicio
    def setHrFin(self, hrFin):
        self.__hrFin = hrFin

    def __str__(self):
        return f"Nombre: {self.__nombre}, Hora de Inicio: {self.__hrInicio}, Hora de Fin: {self.__hrFin}\n"