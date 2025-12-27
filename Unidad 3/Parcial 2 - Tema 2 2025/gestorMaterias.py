from claseMateria import materia


class gestorMat:
    __listaMat:list

    def __init__(self):
        self.__listaMat=[]

    def agregarMat(self,mat):
        i=0
        band=False
        if isinstance(mat,materia):
            while i<len(self.__listaMat) and band==False: 
                if mat.getCodigo()==self.__listaMat[i].getCodigo():
                    band=True
                    raise ValueError
                i+=1
            if band==False:
                self.__listaMat.append(mat)
        else:
            raise TypeError       
        
    def agregarTema(self):
        i=0
        band=False
        mate=input("Ingrese el nombre de la materia a la que desea agregar un tema\n").lower()
        while i<len(self.__listaMat) and band==False:
            if mate==self.__listaMat[i].getNombre().lower():
                tema=input("Ingrese el nombre del tema que desea agregar\n").lower()
                des=input("Ingrese la descripcion del tema a agregar\n").lower()
                self.__listaMat[i].agregarTema(tema,des)
                band=True
            i+=1
        if band==False:
            print("No existe esa materia\n")

    def buscarMat(self):
        num=int(input("Ingrese el numero de año para buscar una materia\n"))
        for mat in self.__listaMat:
            if num==mat.getNumA():
                if mat.getDespliegue().lower()=="anual":
                    print(f"Nombre de la materia:{mat.getNombre()}\n")
                    print("Temas:\n")
                    mat.mostrarTemas()

    def buscarPorTema(self):
        tema=input("Ingrese el nombre del tema\n").lower()
        i=0
        band=False
        while i<len(self.__listaMat) and band==False:
            if self.__listaMat[i].buscarTema(tema)==True:
                band=True
            i+=1
        if band==False:
            print("No se encontro\n")

        
