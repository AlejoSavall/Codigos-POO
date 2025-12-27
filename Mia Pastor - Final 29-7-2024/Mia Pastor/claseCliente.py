class cliente:
    __nomyap: str
    __mail: str
    __contra: str
    __dir: str
    __tel: str

    def __init__(self, na, m, c, d, t):
        self.__nomyap=na
        self.__mail=m
        self.__contra=c
        self.__dir=d
        self.__tel=t

    def getNomyAp(self):
        return self.__nomyap
    
    def getMail(self):
        return self.__mail
    
    def getContra(self):
        return self.__contra
    
    def getDir(self):
        return self.__dir
    
    def getTel(self):
        return self.__tel