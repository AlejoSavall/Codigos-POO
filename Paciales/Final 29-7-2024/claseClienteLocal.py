class clienteLocal:
    __nombre:str
    __apellido:str
    __email:str
    __contraseña:str
    __direcPos:str
    __telefono:str

    def __init__(self,nom,apell,email,cont,dp,tele):
        self.__nombre=nom
        self.__apellido=apell
        self.__email=email
        self.__contraseña=cont
        self.__direcPos=dp
        self.__telefono=tele

    def getNom(self):
        return self.__nombre
    def getApe(self):
        return self.__apellido
    def getEmail(self):
        return self.__email
    def getCont(self):
        return self.__contraseña
    def getDp(self):
        return self.__direcPos
    def getTel(self):
        return self.__telefono
    
    def setNom(self,nom):
        self.__nombre=nom
    def setApe(self,apell):
        self.__apellido=apell
    def setEmail(self,email):
        self.__email=email
    def setCont(self,cont):
        self.__contraseña=cont
    def setDp(self,dp):
        self.__direcPos=dp
    def setTel(self,tele):
        self.__telefono=tele
    