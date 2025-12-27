class facultad:
    __codFacultad:int
    __nombre:str
    __direccion:str
    __localidad:str
    __telefono:int

    def __init__(self,codFacultad,nombre,direccion,localidad,telefono):
        self.__codFacultad=codFacultad
        self.__nombre=nombre
        self.__direccion=direccion
        self.__localidad=localidad
        self.__telefono=telefono
    
    def getCodFacultad(self):
        return self.__codFacultad
    def getNombre(self):
        return self.__nombre
    def getDireccion(self):
        return self.__direccion
    def getLocalidad(self):
        return self.__localidad
    def getTelefono(self):
        return self.__telefono