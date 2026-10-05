from rich import print,inspect
from hashlib import sha256
import pwinput


class BankAccount:
    def __init__(self,id:str,name:str,balance:float,password=None):
        self._id=id
        self._titular=name
        self.__balance=balance
        if password == None:
            password=self.asks_password()
        while len(password) < 6:
            password=self.asks_password()
        self.__hash=sha256(password.encode()).hexdigest()
        print(f"Conta {self._id} criada com sucesso. Saldo atual de R${self.__balance:.2f}.")
            
    @property
    def name(self):
        return self._titular

    @name.setter
    def name(self,name):
        key=self.asks_password()
        if self.validate_password(key) == True:
            self._titular = name
        

    def validate_password(self,key) -> bool:
        if self.__hash == key:
            return True
        return False


    def asks_password(self):
        key=pwinput.pwinput(prompt="Senha: ")
        while len(key) < 6:
            key=pwinput.pwinput(prompt="Senha: ")
        key=sha256(key.encode()).hexdigest()
        return  key
        

    def withdraw(self,value:float,key:str = None): # se não tem senha eu pessoa com a função e ja trato ela passo o ask porem ele ja retorna em hash digest  pporem quando eu passo senha eu não trato a entrada 
        if key == None:
          key=self.asks_password()
        else:
            key=sha256(key.encode()).hexdigest()

        if  self.validate_password(key) == True:
            if value > 0 and self.__balance >= value:
                self.__balance=self.__balance - value
                print(f"Saque de R${value:.2f} autorizado na conta {self._id}.")
        else:
            print("Senha não confere. Saque não autorizado!")
            

    def  deposit(self,value):
        if value > 0:
            self.__balance = self.__balance + value
            print(f"Depósit de R${value:.2f} autorizado na conta {self._id}")











