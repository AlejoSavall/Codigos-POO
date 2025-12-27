class programa:
    __nombre:str
    __codigo:str
    __duracion:int

    def __init__(self, nombre, codigo, duracion):
        self.__nombre=nombre
        self.__codigo=codigo
        self.__duracion=duracion

    def getNom(self):
        return self.__nombre

    def getCod(self):
        return self.__codigo

    def getDur(self):
        return self.__duracion

    def __str__(self):
        return f"Nombre: {self.__nombre}, Codigo: {self.__codigo}, Duracion: {self.__duracion} horas"