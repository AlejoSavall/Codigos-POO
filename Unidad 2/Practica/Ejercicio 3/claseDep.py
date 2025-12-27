class departamento:
    __identificador:int
    __nombre:str
    
    def __init__(self,id,nom):
        self.__identificador=id
        self.__nombre=nom

    def getNom(self):
        return self.__nombre