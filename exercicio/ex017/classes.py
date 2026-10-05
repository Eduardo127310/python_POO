class Number:
    def __init__(self,value:int|float):
        self.value=value

    def fold(self):
        self.value=self.value*2

    def __str__(self):
        return f'Tenho o número {self.value} dentro número'

class Text:
    def __init__(self,txt:str = ""):
        self.text=txt

    def fold(self):
        self.text=self.text+" "+self.text
    
    def __str__(self):
        return f"Tenho o texto '{self.text}' dentro do Texto"


class List:
    def __init__(self,lst:list=[]):
        self.values=lst

    def fold(self):
        self.values=self.values+self.values
    
    def __str__(self):
        return f'Tenho os itens {self.values} dentro da Lista'


class Paper:
    def __init__(self):
        self.is_fold = False

    def fold(self):
            self.is_fold =True
    
    def __str__(self):
        return f'O papel está {'novo' if not self.is_fold else 'dobrado'}'


class House:
    def __init__(self):
        pass

    def fold(self):
            pass
    
    def __str__(self):
        return f'Era uma casa,muito engraçada...'
    

# DUNCK TYPING

def try_to_bend(object):
    try:
        object.fold()
    except:
         print(f'Tive dificuldades para dobrar {object.__class__.__name__}')

     