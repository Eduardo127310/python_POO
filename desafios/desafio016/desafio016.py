from rich import print
class employee:
    def __init__(self,name,sector,position):
        self.name=name
        self.sector=sector
        self.position=position
    def toPresent(self) -> str:
        return (f":handshake: Olá, sou [blue]{self.name}[/blue] e sou {self.position} do setor de {self.sector}")

c1 = employee("Maria","Administração","Diretora")
c2 = employee("Pedro","TI","Programador")

print(c1.toPresent())
print(c2.toPresent())