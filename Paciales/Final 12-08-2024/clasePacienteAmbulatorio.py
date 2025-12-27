from clasePaciente import paciente

class pacienteAmbulatorio(paciente):
    __histMed:str
    __alergias:str
    __obraSocial:str

    def __init__(self,nom,ap,em,tel,**kwargs):
        super().__init__(nom,ap,em,tel)
        self.__histMed=kwargs['hist']
        self.__alergias=kwargs['alergias']
        self.__obraSocial=kwargs['obra']

    def getHistMed(self):
        return self.__histMed
    def getAlergias(self):
        return self.__alergias
    def getObraSocial(self):
        return self.__obraSocial
    
    def setHistMed(self,hist):
        self.__histMed=hist
    def setAlergias(self,alergias):
        self.__alergias=alergias
    def setObraSocial(self,obra):
        self.__obraSocial=obra

    def calcularImporte(self):
        precio=0
        if self.__obraSocial.lower()=='provincia':
            precio=(self.getValorConsulta()-15000)+5000
        elif self.__obraSocial.lower()=='osde':
            precio=(self.getValorConsulta()-15000)+2000
        else:
            precio=(self.getValorConsulta()-15000)+10000
        return precio

    def __str__(self):
        return f"Nombre: {self.getNom()}, Apellido: {self.getApe()}, Email: {self.getEmail()}, Telefono: {self.getTel()}, Historial Medico: {self.__histMed}, Alergias: {self.__alergias}, Obra Social: {self.__obraSocial}, Valor de Consulta: {self.getValorConsulta()}"