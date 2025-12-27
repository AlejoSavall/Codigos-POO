class tema:
    __nombre:str
    __descripcion:str

    def __init__(self, nom, desc):
        self.__nombre = nom
        self.__descripcion = desc

    def getNombre(self):
        return self.__nombre
    def getDescripcion(self):
        return self.__descripcion
    
    
        