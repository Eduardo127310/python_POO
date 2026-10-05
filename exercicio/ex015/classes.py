class Wallet:
    def __init__(self,value:int|float = 0):
        self.__balance = value



    def __str__(self):
        return f"Você R${self.__balance:.2f} na carteira"
    
    @property
    def balance(self,value):
        return self.__balance

    @balance.setter
    def balance(self,value):
        raise PermissionError("Você não tem autorização para alterar o balance desse jeito")

    def __eq__(self,other):
        if self.__balance == other.__balance:
            return True
        else:
            return False

    def __iadd__(self,value:int|float):
        self.__balance =self.__balance + value
        return self

    def __isub__(self,value:int|float):
        self.__balance = self.__balance - value
        return self

    def __le__(self,other):
        if self.__balance <= other.__balance:
            return True
        else:
            return False