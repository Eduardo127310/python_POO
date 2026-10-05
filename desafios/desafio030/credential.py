from hashlib import sha256
from rich import print,inspect
class Crendential:
    def __init__(self,hash=""):
        self.__hash =  sha256(str(hash).encode()).hexdigest()

    @property
    def password(self):
        return self.__hash

    @password.setter
    def password(self,key):
        self.__hash= sha256(str(key).encode()).hexdigest()


    def validation(self,key):
        if self.__hash == sha256(key.encode()).hexdigest(): 
            return("Senha bate!\n[green]True[/]")
        else:
           return("Senha não bate!\n[red]False[/]")


