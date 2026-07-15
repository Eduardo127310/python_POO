class Assessment:
    def __init__(self,name,discipline,notice = 0):
        self.name=name
        self.discipline=discipline
        self._notice=notice # Atributo protect (#)
    # Métodos acessores
    def get_notice(self): #Método Geeter
        return self._notice

    def set_notice(self,value): # Método Setter
        if  0 <= value <= 10:
            self._notice=value
        else:
            print("Nota inválida!")

    
