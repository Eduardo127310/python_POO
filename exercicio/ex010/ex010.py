class Assessment:
    def __init__(self,name,discipline,notice = 0):
        self.name=name
        self.discipline=discipline
        self._notice=notice # Atributo protect (#)

    # Criando Atributo Validável
    @property
    def notice(self): #getter
         return self._notice
    @notice.setter
    def  notice(self,value):
        if  0 <= value <= 10:
            self._notice=value
        else:
            print("Nota inválida!")


    @notice.deleter
    def notice(self):
      pass