from rich import print,inspect
class Diary:
    def __init__(self,password = "CeV!@"):
        self.__secret=[]
        self.__password=password
    def to_write(self,msg):
        self.__secret.append(msg)
    def to_read(self,password = None):
        if password != self.__password:
            raise "Senha inválida! Você não pode ler meu diário!"
        else:
            print("[green]Diário LIBERADO![/]")
            for i in self.__secret:
                print(f"- {i}")
   
    @property
    def password(self):
      raise PermissionError ("Ninguém tem permissão de ver a senha")
