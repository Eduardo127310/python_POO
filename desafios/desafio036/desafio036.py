from abc import ABC,abstractmethod
import locale

class Payment(ABC):
    def __init__(self,value):
        self._value = value

    @property
    def fvalue(self):
        locale.setlocale(locale.LC_ALL,"pt_BR.UTF-8")
        return locale.currency(self._value,grouping=True)
    @property
    def value(self):
         return self._value
    
    @value.setter
    def value(self,value):
        if value > 0:
            self._value = value
        else:
            raise ValueError("O pagamento só pode ser efetuado para valores Positivos")


    def Pay(self):
        pass


class Bank_slip(Payment):
    def __init__(self,value):
       super().__init__(value)

    def Pay(self):
     return f"Pagamento CONFIRMADO de R$ {self.fvalue} via Boleto"
    


class Pix(Payment):
    def __init__(self,value):
        super().__init__(value)
    def Pay(self):
        return f"Pagamento CONFIRMADO de R$ {self.fvalue} via Pix"
    

class Credit(Payment):
    def __init__(self, value):
        super().__init__(value)
    def Pay(self):
         return f"Pagamento CONFIRMADO de R$ {self.fvalue} via Credito"
    


def complete_purchase(object,value):
    obj = object(value)
    print(obj.Pay())

    
