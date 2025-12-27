class libro:
    __titulo:str
    __autor:str
    __lsbn:str
    __genero:str

    def __init__(self,tit,aut,lsbn,gen):
        self.__titulo=tit
        self.__autor=aut
        self.__lsbn=lsbn
        self.__genero=gen

    def getTit(self):
        return self.__titulo
    def getAutor(self):
        return self.__autor
    def getLsbn(self):
        return self.__lsbn
    def getGen(self):
        return self.__genero
    