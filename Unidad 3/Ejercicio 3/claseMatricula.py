from claseEmpleado import empleado
from clasePrograma import programa

class matricula:
    __fecha:str
    __empleados:empleado
    __programas:programa

    def __init__(self,fecha,emp,prog):
        self.__fecha=fecha
        self.__empleados=emp
        self.__programas=prog


    def getFecha(self):
        return self.__fecha

    def getEmp(self):
        return self.__empleados

    def getPro(self):
        return self.__programas

    def __str__(self):
        return f"Fecha: {self.__fecha}, Empleado: {self.__empleados.getNya()}, Programa: {self.__programas.getNom()}"