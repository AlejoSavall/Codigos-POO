

class paciente:
    __nombre:str
    __apellido:str
    __email:str
    __telefono:int
    __ValorConsulta=15000

    def __init__(self,nom,ap,em,tel):
        self.__nombre=nom
        self.__apellido=ap
        self.__email=em
        self.__telefono=tel

    def getNom(self):
        return self.__nombre
    def getApe(self):
        return self.__apellido
    def getEmail(self):
        return self.__email
    def getTel(self):
        return self.__telefono
    def getValorConsulta(self):
        return self.__ValorConsulta
    
    def setNom(self,nom):
        self.__nombre=nom
    def setApe(self,ap):
        self.__apellido=ap
    def setEmail(self,em):
        self.__email=em
    def setTel(self,tel):
        self.__telefono=tel

    @classmethod
    def setValor(cls,val):
        anterior=cls.__ValorConsulta
        cls.__ValorConsulta=val
        print(f"Valor anterior: {anterior}\nValor nuevo: {val}")

    def __str__(self):
        return f"Nombre: {self.__nombre}, Apellido: {self.__apellido}, Email: {self.__email}, Telefono: {self.__telefono}, Valor de Consulta: {self.__ValorConsulta}"

