from clasePaciente import paciente

class pacienteHospitalizado(paciente):
    __numHab:int
    __fechaIng:str
    __diagnostico:str
    __cantDias:int
    __importe:float

    def __init__(self, nom, ap, em, tel,**kwargs):
        super().__init__(nom, ap, em, tel)
        self.__numHab=kwargs['num']
        self.__fechaIng=kwargs['fecha']
        self.__diagnostico=kwargs['diag']
        self.__cantDias=kwargs['cantDias']
        self.__importe=kwargs['importe']


    def getNum(self):
        return self.__numHab
    def getFechaIng(self):
        return self.__fechaIng
    def getDiagnostico(self):
        return self.__diagnostico
    def getCantDias(self):
        return self.__cantDias
    def getImporte(self):
        return self.__importe
    
    def setNum(self,num):
        self.__numHab=num   
    def setFechaIng(self, fecha):
        self.__fechaIng=fecha
    def setDiagnostico(self, diag):
        self.__diagnostico=diag
    def setCantDias(self, cantDias):
        self.__cantDias=cantDias
    def setImporte(self, importe):
        self.__importe=importe

    def calcularImporte(self):
        precio=(self.__cantDias*150000)+self.__importe+15000
        return precio


    def __str__(self):
        return f"Nombre: {self.getNom()}, Apellido: {self.getApe()}, Email: {self.getEmail()}, Telefono: {self.getTel()}, Numero de Habitacion: {self.__numHab}, Fecha de Ingreso: {self.__fechaIng}, Diagnostico: {self.__diagnostico}, Cantidad de Dias: {self.__cantDias}, Importe: {self.__importe}, Valor de Consulta: {self.getValorConsulta()}"