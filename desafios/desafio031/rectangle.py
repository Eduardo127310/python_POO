from rich import print,inspect
class Rectangle:
    def __init__(self,base=1,height=1):
        self._base=None
        self._height=None
        self._area =  None
        self.base=base
        self.height=height
        



    @property
    def height(self):
        return self._height

    @height.setter
    def height(self,value):
        if  (value > 0 and isinstance(value,float)) or (value > 0 and isinstance(value,int)):
            self._height=value
        else:
            raise ValueError("Valor inválido para a base.")

    @property
    def base(self):
        return self._base

    @base.setter
    def base(self,value):
        if (value > 0 and isinstance(value,float)) or (value > 0 and isinstance(value,int)):
            self._base=value
        else:
            raise ValueError("Valor inválido para a altura.")

    @property
    def area(self):
        self._area= self._height * self._base
        return self._area
    
    @property
    def measures(self):
        return f"Base = {self._base}\nÁltura = {self._height}\nÁrea = {self.area}"

    @measures.setter
    def measures(self,values: tuple[float,float]):
        self._base=values[0]
        self._height=values[1]
        self._area
    
        
    

